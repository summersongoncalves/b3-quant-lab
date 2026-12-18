"""Setup S2 (user, 2026-12-17): buy the retest of an earlier bottom (support),
sell at the top in between (resistance). Stocks, 5-minute candles, day trade.

Rules fixed BEFORE looking at any result (pre-registered):
  - bottom ("fundo marcado"): a candle whose low is strictly below the lows of
    the 2 candles before and the 2 after. It only exists after those 2 candles
    close (no look-ahead). Same day only.
  - the level is ARMED once price has risen at least ARM_MULT x the stop
    distance above it (a real move away, not sideways noise)
  - entry (main, "limitada"): buy limit 1 cent above the level, filled when a
    candle trades down to the level itself (1 cent through the order, so the
    fill is not just a touch). If several armed levels are hit, the highest one.
  - stop: STOP_PCT below the level (rounded up to whole cents); 1 cent of
    slippage when it fires
  - target: the highest high between the bottom and the entry, minus 1 cent
    (limit, no slippage). Skip if it is closer than the stop.
  - candle management on 5-minute bars, pessimistic: on the entry candle only
    the stop is checked; stop and target in the same candle count as stop
  - entries 10:30 to 60 min before that day's close; exit at the close of the
    last regular candle (close - 1 cent) if nothing hit. B3 closes 16:55 in
    Mar-Oct and 17:55 in Nov-Feb, so the close is read per day.
  - one trade at a time per stock. A level that hit its target stays alive and
    must be armed again; a level broken by the stop distance is dead.
  - also registered now, reported separately: the mirror for selling short at a
    resistance, the "confirmação" variant (the touch candle closes green above
    the level, buy at the next open + 1 cent), and the previous day's low/high
    as the level.
  - baseline: each trade copied to a random day and time of the same stock with
    the same stop and target distances. If the level matters, the real trades
    must beat this copy.
  - costs: B3 day-trade fees both sides (no brokerage at Clear) + the slippage
    above. Results in % of the entry price and in R$ for R$ 5,000 per trade.
  - holdout never read.
"""

import json
from datetime import datetime

import numpy as np
import pandas as pd

from quantlab.backtest.instruments import STOCK
from quantlab.config import REPORTS_DIR
from quantlab.data import store
from quantlab.research.setup_s1 import allowed_days, summarize
from quantlab.research.sniper_study import _stats

SYMBOLS = ["BBAS3", "PETR4", "VALE3", "ITUB4", "BBDC4", "B3SA3", "ABEV3", "ITSA4", "WEGE3", "PETR3"]
STOP_PCT = 0.003
ARM_MULT = 2
SWING = 2
TICK = 0.01
FEE = STOCK.fee_rate_daytrade
FIRST_ENTRY_MIN = 10 * 60 + 30
LAST_REGULAR_MIN = 17 * 60 + 50
LAST_ENTRY_BARS = 12  # 60 minutes before the last regular candle
CAPITAL = 5000.0
MORNING_END_MIN = 13 * 60
SEED = 17


def _cents_up(x: float) -> float:
    return np.ceil(round(x / TICK, 6)) * TICK


def _manage(o, h, l, c, k, entry, stop, target, entry_bar: bool):
    """Exit price and reason for candle k, or None if still open."""
    if entry_bar:
        if l[k] <= stop:
            return stop - TICK, "stop"
        return None
    if o[k] <= stop:
        return o[k] - TICK, "stop (abriu além)"
    if l[k] <= stop:
        return stop - TICK, "stop" if h[k] < target else "stop (alvo no mesmo candle)"
    if o[k] >= target:
        return o[k], "alvo"
    if h[k] >= target:
        return target, "alvo"
    return None


def _day(o, h, l, c, tmin, mode: str, source: str, prev_level: float | None, target_mode: str = "topo") -> list[dict]:
    """Long rules on one day's arrays (shorts call this with mirrored prices)."""
    n = len(o)
    end = int(np.nonzero(tmin <= LAST_REGULAR_MIN)[0][-1])
    can_enter = (tmin >= FIRST_ENTRY_MIN) & (np.arange(n) <= end - LAST_ENTRY_BARS)
    levels: list[dict] = []
    if source == "dia anterior" and prev_level is not None:
        levels.append({"L": prev_level, "sd": _cents_up(abs(prev_level) * STOP_PCT), "peak": -np.inf, "touches": 0, "born": 0, "since": 0})
    trades, pos, pending = [], None, None
    tops: list[tuple[int, float]] = []  # marked tops (resistances), same rule as the bottoms

    def pick_target(lv, entry, stop):
        if target_mode == "1:1":
            return entry + (entry - stop), True
        if target_mode == "resistência":
            near = [p for k, p in tops if k > lv["since"] and p - TICK > entry]
            if near:
                return near[-1] - TICK, True
        target = lv["peak"] - TICK
        return target, target - entry >= entry - stop

    for i in range(end + 1):
        j = i - SWING - 1  # bottom confirmed at the close of the previous candle
        if source == "fundo marcado" and j >= SWING:
            if l[j] < min(l[j - 2], l[j - 1], l[j + 1], l[j + 2]):
                levels.append({"L": l[j], "sd": _cents_up(abs(l[j]) * STOP_PCT),
                               "peak": h[j + 1:i].max(), "touches": 0, "born": j, "since": j})
        if j >= SWING and h[j] > max(h[j - 2], h[j - 1], h[j + 1], h[j + 2]):
            tops.append((j, h[j]))

        if pending is not None:  # confirmação: buy at this open
            lv = pending
            pending = None
            entry = o[i] + TICK
            stop, target = lv["L"] - lv["sd"], lv["peak_at_touch"] - TICK
            if o[i] > stop and target - entry >= entry - stop:
                pos = {"i": i, "entry": entry, "stop": stop, "target": target, "level": lv["L"],
                       "touch": lv["touches"], "fresh": True}

        if pos is None and pending is None and can_enter[i]:
            armed = [lv for lv in levels if lv["peak"] >= lv["L"] + ARM_MULT * lv["sd"] and l[i] <= lv["L"]]
            if armed:
                lv = max(armed, key=lambda x: x["L"])
                stop, target = lv["L"] - lv["sd"], lv["peak"] - TICK
                if mode == "limitada":
                    entry = min(o[i], lv["L"] + TICK)
                    target, ok = pick_target(lv, entry, stop)
                    if o[i] > stop and ok:
                        pos = {"i": i, "entry": entry, "stop": stop, "target": target, "level": lv["L"],
                               "touch": lv["touches"], "fresh": True}
                elif c[i] > o[i] and c[i] > lv["L"] and l[i] > stop and i + 1 <= end - LAST_ENTRY_BARS + 1:
                    pending = {**lv, "peak_at_touch": lv["peak"]}

        if pos is not None:
            out = _manage(o, h, l, c, i, pos["entry"], pos["stop"], pos["target"], pos["fresh"])
            pos["fresh"] = False
            if out is None and i == end:
                out = (c[i] - TICK, "fim do dia")
            if out is not None:
                exit_px, reason = out
                trades.append({"bar": pos["i"], "exit_bar": i, "entry": pos["entry"], "exit": exit_px,
                               "stop": pos["stop"], "target": pos["target"], "level": pos["level"],
                               "touch": pos["touch"], "reason": reason})
                pos = None

        for lv in levels:  # levels learn from this candle
            if l[i] <= lv["L"] - lv["sd"]:
                lv["dead"] = True
            elif l[i] <= lv["L"]:
                lv["touches"] += 1
                lv["peak"] = -np.inf
                lv["since"] = i
            else:
                lv["peak"] = max(lv["peak"], h[i])
        levels = [lv for lv in levels if not lv.get("dead")]
    return trades


def _finish(t: dict, sign: int, day, tmin, symbol: str) -> dict:
    entry, exit_ = sign * t["entry"], sign * t["exit"]
    per_share = sign * (exit_ - entry) - FEE * (entry + exit_)
    pct = per_share / entry * 100
    return {"symbol": symbol, "day": day.date(), "time": f"{tmin // 60:02d}:{tmin % 60:02d}",
            "side": "compra" if sign > 0 else "venda", "entry": entry, "exit": exit_,
            "stop": sign * t["stop"], "target": sign * t["target"], "level": sign * t["level"],
            "touch": int(t["touch"]), "reason": t["reason"], "points": pct, "brl": pct / 100 * CAPITAL,
            "risk_pct": abs(t["entry"] - t["stop"]) / abs(t["entry"]) * 100,
            "reward_pct": abs(t["target"] - t["entry"]) / abs(t["entry"]) * 100}


def simulate(df: pd.DataFrame, symbol: str, side: str, mode: str, source: str, days: list,
             target_mode: str = "topo") -> pd.DataFrame:
    sign = 1 if side == "compra" else -1
    day_index = df.index.normalize()
    daily = df.groupby(day_index).agg(low=("low", "min"), high=("high", "max"))
    prev = (daily["low"] if sign > 0 else daily["high"]).shift(1)
    out = []
    for d in days:
        bars = df[day_index == d]
        if len(bars) < 20:
            continue
        o, h, l, c = (bars[k].to_numpy(float) for k in ("open", "high", "low", "close"))
        if sign < 0:
            o, h, l, c = -o, -l, -h, -c
        tmin = (bars.index.hour * 60 + bars.index.minute).to_numpy()
        pl = prev.get(d)
        pl = None if pl is None or np.isnan(pl) else sign * pl
        for t in _day(o, h, l, c, tmin, mode, source, pl, target_mode):
            out.append(_finish(t, sign, d, int(tmin[t["bar"]]), symbol))
    return pd.DataFrame(out)


def random_copy(trades: pd.DataFrame, data: dict, rng) -> pd.DataFrame:
    """Same stop/target distances, random day and time of the same stock."""
    out = []
    for t in trades.itertuples():
        df, days = data[t.symbol]
        sign = 1 if t.side == "compra" else -1
        for _ in range(20):
            d = days[rng.integers(len(days))]
            bars = df[df.index.normalize() == d]
            tmin = (bars.index.hour * 60 + bars.index.minute).to_numpy()
            end = int(np.nonzero(tmin <= LAST_REGULAR_MIN)[0][-1])
            ok = np.nonzero((tmin >= FIRST_ENTRY_MIN) & (np.arange(len(bars)) <= end - LAST_ENTRY_BARS))[0]
            if len(ok):
                break
        k0 = int(ok[rng.integers(len(ok))])
        o, h, l, c = (sign * bars[k].to_numpy(float) for k in ("open", "high", "low", "close"))
        if sign < 0:
            h, l = l, h
        entry = o[k0]
        stop = entry - _cents_up(abs(entry) * t.risk_pct / 100)
        target = entry + _cents_up(abs(entry) * t.reward_pct / 100)
        res = None
        for k in range(k0, end + 1):
            res = _manage(o, h, l, c, k, entry, stop, target, k == k0)
            if res is None and k == end:
                res = (c[k] - TICK, "fim do dia")
            if res is not None:
                break
        tr = {"entry": entry, "exit": res[0], "stop": stop, "target": target, "level": entry, "touch": 0, "reason": res[1]}
        out.append(_finish(tr, sign, d, int(tmin[k0]), t.symbol))
    return pd.DataFrame(out)


def _row(trades: pd.DataFrame, days: list) -> dict:
    if trades.empty:
        return {"trades": 0}
    s = summarize(trades, days)
    st = _stats(trades, "points")
    target = trades["reason"].eq("alvo").mean()
    return {"trades": s["trades"], "win_rate": s["win_rate"], "avg_pct": s["avg_points"], "median_pct": float(trades["points"].median()),
            "total_brl": s["total_brl"], "profit_factor": s["profit_factor"], "max_dd_brl": s["max_drawdown_brl"],
            "sharpe": s["sharpe"], "psr": s["psr"], "t_days": st["t_days"], "target_share": float(target),
            "avg_risk_pct": float(trades["risk_pct"].mean()), "avg_reward_pct": float(trades["reward_pct"].mean()),
            "reasons": s["reasons"]}


VARIANTS = [  # (side, mode, source); the first one is the main, pre-registered test
    ("compra", "limitada", "fundo marcado"),
    ("venda", "limitada", "fundo marcado"),
    ("compra", "confirmação", "fundo marcado"),
    ("venda", "confirmação", "fundo marcado"),
    ("compra", "limitada", "dia anterior"),
    ("venda", "limitada", "dia anterior"),
]

# Second round (registered 2026-12-17, after the first result, from the user's own
# trade): same entry and stop, only the target changes.
#   resistência = the most recent marked top (2 candles each side) formed after the
#                 bottom (or after the last touch), above the entry; minus 1 cent.
#                 No minimum distance. Without such a top, the old target is used.
#   1:1         = target at the same distance as the stop.
TARGET_VARIANTS = [  # (side, mode, source, target)
    ("compra", "limitada", "fundo marcado", "resistência"),
    ("venda", "limitada", "fundo marcado", "resistência"),
    ("compra", "limitada", "fundo marcado", "1:1"),
    ("venda", "limitada", "fundo marcado", "1:1"),
]


def run(variants_spec=None, tag: str = "suporte_resistencia") -> dict:
    variants_spec = variants_spec or [(*v, "topo") for v in VARIANTS]
    data, audit = {}, {}
    for s in SYMBOLS:
        df = store.load(s, "M5")
        keep, a = allowed_days(df)
        data[s] = (df, keep)
        audit[s] = {**a, "period": [str(df.index[0].date()), str(df.index[-1].date())]}
    all_days = sorted({d for _, keep in data.values() for d in keep})
    rng = np.random.default_rng(SEED)

    variants = []
    for side, mode, source, target in variants_spec:
        trades = pd.concat([simulate(df, s, side, mode, source, keep, target) for s, (df, keep) in data.items()], ignore_index=True)
        base = random_copy(trades, data, rng) if len(trades) else trades
        v = {"side": side, "mode": mode, "source": source, "target": target, "summary": _row(trades, all_days),
             "random": _row(base, all_days), "trades": trades}
        if len(trades):
            morning = trades["time"].map(lambda x: int(x[:2]) * 60 + int(x[3:]) < MORNING_END_MIN)
            years = trades["day"].map(lambda d: d.year)
            v["by"] = {
                "manhã": _row(trades[morning], all_days), "tarde": _row(trades[~morning], all_days),
                "1º reteste do nível": _row(trades[trades["touch"] == 0], all_days),
                "nível já testado antes": _row(trades[trades["touch"] > 0], all_days),
                **{f"ano {y}": _row(trades[years == y], all_days) for y in sorted(years.unique())},
                **{s: _row(trades[trades["symbol"] == s], all_days) for s in SYMBOLS},
            }
        variants.append(v)

    out_dir = REPORTS_DIR / "estudos" / f"{datetime.now():%Y%m%d-%H%M%S}_{tag}"
    out_dir.mkdir(parents=True, exist_ok=True)
    for v in variants:
        if len(v["trades"]):
            v["trades"].to_csv(out_dir / f"trades_{v['side']}_{v['mode']}_{v['source'].replace(' ', '_')}_{v['target'].replace(':', 'x')}.csv", index=False)
    result = {"study": tag, "created": datetime.now().isoformat(timespec="seconds"),
              "params": {"stop_pct": STOP_PCT, "arm_mult": ARM_MULT, "swing": SWING, "capital": CAPITAL, "fee_rate": FEE},
              "audit": audit, "variants": [{k: v[k] for k in v if k != "trades"} for v in variants]}
    (out_dir / "report.json").write_text(json.dumps(result, indent=2, ensure_ascii=False, default=str), encoding="utf-8")
    (out_dir / "report.md").write_text(_markdown(result), encoding="utf-8")
    result["report_dir"] = str(out_dir)
    return result


def _brl(x: float) -> str:
    return f"R$ {x:,.0f}".replace(",", ".")


def _line(name: str, r: dict) -> str:
    if not r.get("trades"):
        return f"| {name} | 0 | | | | | | |"
    n = f"{r['trades']:,}".replace(",", ".")
    return (f"| {name} | {n} | {r['win_rate']:.0%} | {r['avg_pct']:+.3f}% | {_brl(r['total_brl'])} | "
            f"{r['profit_factor']:.2f} | {r['t_days']:+.1f} | {r['target_share']:.0%} |")


def _markdown(r: dict) -> str:
    p = r["params"]
    head = "| Grupo | Operações | Acerto | Média por op. (líquida) | Total (R$ 5 mil/op.) | Fator de lucro | t (dias) | Saiu no alvo |"
    sep = "|---|---|---|---|---|---|---|---|"
    lines = [
        "# Setup S2: compra no reteste do fundo, venda na resistência (10 ações, 5 min)",
        "",
        f"Gerado em {r['created']}. Holdout não usado. Regras fixadas antes de rodar (ver `level_study.py`).",
        "",
        "## Como ler",
        f"- Stop {p['stop_pct']:.1%} abaixo do fundo; o fundo só vale depois de o preço subir {p['arm_mult']}× o stop. Alvo = topo entre o fundo e a volta.",
        "- **Média por op.**: ganho líquido (taxas B3 + deslizamento no stop) em % do preço de entrada.",
        "- **Total**: soma em R$ operando R$ 5 mil por vez (≈ 300 BBAS3).",
        "- **Fator de lucro**: ganhos ÷ perdas; acima de 1 ganha.",
        "- **t (dias)**: cada dia vale uma observação; acima de ~2 começa a ser difícil ser acaso.",
        "- **Aleatório**: as mesmas operações (mesmo stop e alvo) em dia e hora sorteados. Se o nível importa, o real tem que ganhar do aleatório.",
        "",
        "## Resultado",
        "",
        head, sep,
    ]
    for v in r["variants"]:
        name = f"{v['side']} · {v['mode']} · {v['source']} · alvo {v.get('target', 'topo')}"
        lines.append(_line(f"**{name}**", v["summary"]))
        lines.append(_line(f"↳ aleatório com o mesmo stop/alvo", v["random"]))
    main = r["variants"][0]
    if main.get("by"):
        lines += ["", "## Primeira variante da tabela, por recorte", "", head, sep]
        lines += [_line(k, x) for k, x in main["by"].items()]
        s = main["summary"]
        lines += ["", f"Risco médio {s['avg_risk_pct']:.2f}% · alvo médio {s['avg_reward_pct']:.2f}% · "
                  f"PSR {s['psr']:.0%} · saídas: " + ", ".join(f"{k} {v:.0%}" for k, v in s["reasons"].items())]
    lines += ["", "## Auditoria", "", "| Ação | Período | Dias usados | Incompletos | Gap grande |", "|---|---|---|---|---|"]
    for s, a in r["audit"].items():
        lines.append(f"| {s} | {a['period'][0]} → {a['period'][1]} | {a['days_used']} de {a['days_total']} | {a['excluded_partial']} | {a['excluded_gap']} |")
    lines += [
        "",
        "## Limitações",
        "- Candles de 5 min: dentro do candle não se sabe a ordem dos preços, por isso stop e alvo no mesmo candle contam como stop.",
        "- Ordem limitada: assumimos execução quando o preço chega no nível (1 centavo além da ordem); na fila real algumas não executariam.",
        "- Preços sem ajuste de proventos: só afeta o nível do dia anterior em dias ex-dividendo.",
        "- Venda descoberta em day trade é permitida na B3, mas aluguel/limites da corretora não foram modelados.",
    ]
    return "\n".join(lines) + "\n"
