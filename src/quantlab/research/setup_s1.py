"""Setup S1 (user's): EMA 9/21 + pullback to the daily VWAP, WIN and WDO.

Rules (agreed with the user on 2026-12-17, see research/setups-do-usuario.md):
  1. Trend (arms a long): 3 consecutive candles close above EMA9, EMA21, the
     daily VWAP and the day's opening price. Short = mirror.
  2. Slope: at the candle before the fill, EMA9 and EMA21 both higher than one
     candle earlier (lower, for a short). Crossovers are ignored.
  3. Entry: limit order at the previous candle's VWAP (rounded to the tick on
     the conservative side). Filled only if price trades 1 tick through it; a
     candle that opens beyond it fills at the open.
  4. Stop = target = STOP_POINTS from the fill (WIN 150, WDO 2).
  5. Exits are walked on 1-minute bars (on the 5-minute test too, when 1-minute
     data exists). Stop and target in the same minute -> stop. In the fill
     minute only the stop counts.
  6. One trade at a time. After an exit, a new trade needs 3 NEW trend candles.
     Anything open is closed at the last candle of the day.
  7. Morning = entry before 13:00.
  8. Costs: no brokerage (Clear); B3 fees per contract per side from
     instruments.py; limit entry and target without slippage, stop and
     end-of-day exit slip 1 tick.
Excluded days, fixed before any result: incomplete sessions (< 60% of the usual
number of candles) and days whose opening gap is above the 99th percentile of
the period (contract roll on the continuous series, or bad data), plus the
first 2 days (EMA warm-up).
"""

import json
from datetime import datetime, time

import numpy as np
import pandas as pd

from quantlab.backtest.instruments import for_symbol
from quantlab.config import REPORTS_DIR
from quantlab.data import store
from quantlab.research.validation import expected_max_sharpe, probabilistic_sharpe
from quantlab.strategies._helpers import vwap

TREND_BARS = 3
EMA_FAST, EMA_SLOW = 9, 21
STOP_POINTS = {"WIN": 150.0, "WDO": 2.0}
MORNING_END = time(13, 0)
MIN_DAY_SHARE = 0.6
GAP_QUANTILE = 0.99
WARMUP_DAYS = 2
TRADING_DAYS = 252


def indicators(df: pd.DataFrame) -> pd.DataFrame:
    day = df.index.normalize()
    c = df["close"]
    ind = pd.DataFrame(index=df.index)
    ind["ema_f"] = c.ewm(span=EMA_FAST, adjust=False).mean()
    ind["ema_s"] = c.ewm(span=EMA_SLOW, adjust=False).mean()
    ind["vwap"] = vwap(df, "D")
    ind["day_open"] = df.groupby(day)["open"].transform("first")
    above = [c > ind[k] for k in ("ema_f", "ema_s", "vwap", "day_open")]
    below = [c < ind[k] for k in ("ema_f", "ema_s", "vwap", "day_open")]
    ind["up"] = np.logical_and.reduce(above)
    ind["dn"] = np.logical_and.reduce(below)
    ind["rising"] = (ind["ema_f"].diff() > 0) & (ind["ema_s"].diff() > 0)
    ind["falling"] = (ind["ema_f"].diff() < 0) & (ind["ema_s"].diff() < 0)
    return ind


def allowed_days(df: pd.DataFrame) -> tuple[list, dict]:
    g = df.groupby(df.index.normalize())
    n = g.size()
    daily = g.agg(o=("open", "first"), c=("close", "last"))
    gap = (daily["o"] - daily["c"].shift()).abs()
    cut = gap.quantile(GAP_QUANTILE)
    days = n.index[WARMUP_DAYS:]
    partial = set(n.index[n < MIN_DAY_SHARE * n.median()])
    jumps = set(gap.index[gap > cut])
    keep = [d for d in days if d not in partial and d not in jumps]
    return keep, {"days_total": int(len(n)), "excluded_partial": len(partial), "excluded_gap": len(jumps - partial),
                  "gap_cut_points": float(cut), "days_used": len(keep)}


def simulate(df: pd.DataFrame, symbol: str, bar_minutes: int, fine: pd.DataFrame | None = None,
             days: list | None = None) -> pd.DataFrame:
    """Walk the rules over `df` (the timeframe being tested). Exits are checked on
    `fine` bars (1-minute) when given, else on `df` itself."""
    inst = for_symbol(symbol)
    tick, stop = inst.tick_size, STOP_POINTS[symbol[:3]]
    fee = inst.fee_per_contract_daytrade
    ind = indicators(df)
    fine = df if fine is None else fine
    bar_len = pd.Timedelta(minutes=bar_minutes)

    times = df.index
    o, h, l = (df[k].to_numpy(float) for k in ("open", "high", "low"))
    vw, up, dn = ind["vwap"].to_numpy(), ind["up"].to_numpy(), ind["dn"].to_numpy()
    rising, falling = ind["rising"].to_numpy(), ind["falling"].to_numpy()
    ft = fine.index
    fo, fh, fl, fc = (fine[k].to_numpy(float) for k in ("open", "high", "low", "close"))
    fday = ft.normalize()

    by_day = pd.Series(np.arange(len(df)), index=times).groupby(times.normalize())
    keep = set(days) if days is not None else None
    trades = []
    for day, pos in by_day:
        if keep is not None and day not in keep:
            continue
        idx = pos.to_numpy()
        f_lo, f_hi = np.searchsorted(fday, day, "left"), np.searchsorted(fday, day, "right")
        if f_hi == f_lo:
            continue
        cnt_up = cnt_dn = 0
        armed = 0
        k = 0
        while k < len(idx):
            i = idx[k]
            if armed and k > 0:
                p = idx[k - 1]
                if (rising[p] if armed > 0 else falling[p]) and not np.isnan(vw[p]):
                    lim = np.floor(vw[p] / tick) * tick if armed > 0 else np.ceil(vw[p] / tick) * tick
                    fill = None
                    if armed * (o[i] - lim) <= 0:
                        fill = o[i]
                    elif (armed > 0 and l[i] <= lim - tick) or (armed < 0 and h[i] >= lim + tick):
                        fill = lim
                    if fill is not None:
                        t = _manage(armed, fill, lim, tick, stop, times[i], bar_len, ft, fo, fh, fl, fc, f_lo, f_hi)
                        pts = armed * (t["exit_px"] - fill)
                        trades.append({"day": day.date(), "side": armed, "entry_time": t["entry_time"], "entry_px": fill,
                                       "exit_time": t["exit_time"], "exit_px": t["exit_px"], "reason": t["reason"],
                                       "points": pts, "brl": pts * inst.point_value - 2 * fee})
                        exit_bar = t["exit_time"].floor(bar_len)
                        k = int(np.searchsorted(times[idx], exit_bar, "right"))
                        armed, cnt_up, cnt_dn = 0, 0, 0
                        continue
            cnt_up = cnt_up + 1 if up[i] else 0
            cnt_dn = cnt_dn + 1 if dn[i] else 0
            if cnt_up >= TREND_BARS:
                armed = 1
            elif cnt_dn >= TREND_BARS:
                armed = -1
            k += 1
    return pd.DataFrame(trades)


def _manage(side, fill, lim, tick, stop, bar_time, bar_len, ft, fo, fh, fl, fc, f_lo, f_hi) -> dict:
    # Minute of the fill: first fine bar inside the signal candle that reached the order.
    a = int(np.searchsorted(ft[f_lo:f_hi], bar_time, "left")) + f_lo
    b = int(np.searchsorted(ft[f_lo:f_hi], bar_time + bar_len, "left")) + f_lo
    entry = a
    for m in range(a, max(b, a + 1)):
        if m >= f_hi:
            break
        opened_beyond = m == a and side * (fo[m] - lim) <= 0
        traded_through = fl[m] <= lim - tick if side > 0 else fh[m] >= lim + tick
        if opened_beyond or traded_through:
            entry = m
            break
    sl, tp = fill - side * stop, fill + side * stop
    for m in range(entry, f_hi):
        stop_hit = fl[m] <= sl if side > 0 else fh[m] >= sl
        take_hit = (fh[m] >= tp if side > 0 else fl[m] <= tp) and m != entry
        if stop_hit:
            px = sl if m == entry else (min(fo[m], sl) if side > 0 else max(fo[m], sl))
            return {"entry_time": ft[entry], "exit_time": ft[m], "exit_px": px - side * tick,
                    "reason": "stop (alvo no mesmo candle)" if take_hit else "stop"}
        if take_hit:
            px = max(fo[m], tp) if side > 0 else min(fo[m], tp)
            return {"entry_time": ft[entry], "exit_time": ft[m], "exit_px": px, "reason": "alvo"}
    last = f_hi - 1
    return {"entry_time": ft[entry], "exit_time": ft[last], "exit_px": fc[last] - side * tick, "reason": "fim do dia"}


def summarize(trades: pd.DataFrame, days: list) -> dict:
    daily = pd.Series(0.0, index=pd.DatetimeIndex(days).date)
    if len(trades):
        daily = daily.add(trades.groupby("day")["brl"].sum(), fill_value=0.0)
    n = len(trades)
    sd = daily.std()
    sr_d = float(daily.mean() / sd) if sd > 0 else 0.0
    from scipy import stats
    out = {
        "trades": n, "days": len(daily),
        "win_rate": float((trades["points"] > 0).mean()) if n else 0.0,
        "avg_points": float(trades["points"].mean()) if n else 0.0,
        "avg_brl": float(trades["brl"].mean()) if n else 0.0,
        "total_brl": float(trades["brl"].sum()) if n else 0.0,
        "profit_factor": float(trades.loc[trades["brl"] > 0, "brl"].sum() / -trades.loc[trades["brl"] < 0, "brl"].sum())
        if n and (trades["brl"] < 0).any() else float("inf"),
        "max_drawdown_brl": float((daily.cumsum() - daily.cumsum().cummax()).min()),
        "sharpe": sr_d * np.sqrt(TRADING_DAYS), "sharpe_daily": sr_d,
        "skew": float(stats.skew(daily)) if len(daily) > 2 else 0.0,
        "kurtosis": float(stats.kurtosis(daily, fisher=False)) if len(daily) > 3 else 3.0,
        "t_trades": float(trades["brl"].mean() / trades["brl"].std() * np.sqrt(n)) if n > 2 and trades["brl"].std() > 0 else 0.0,
        "reasons": trades["reason"].value_counts(normalize=True).round(3).to_dict() if n else {},
    }
    out["psr"] = probabilistic_sharpe(sr_d, len(daily), out["skew"], out["kurtosis"])
    return out


def _part(trades: pd.DataFrame) -> dict:
    n = len(trades)
    return {"trades": n, "win_rate": float((trades["points"] > 0).mean()) if n else 0.0,
            "avg_points": float(trades["points"].mean()) if n else 0.0, "total_brl": float(trades["brl"].sum()) if n else 0.0}


def run() -> dict:
    variants = []
    for symbol in ("WIN$N", "WDO$N"):
        m1 = store.load(symbol, "M1")
        m5 = store.load(symbol, "M5")
        m5_from_m1 = m1.resample("5min", label="left", closed="left").agg(
            {"open": "first", "high": "max", "low": "min", "close": "last", "volume": "sum"}).dropna()
        for label, df, fine, minutes, main in (
            ("5 min", m5, None, 5, True),
            ("1 min", m1, None, 1, True),
            ("5 min (período do 1 min, saída no 1 min)", m5_from_m1, m1, 5, False),
        ):
            days, audit = allowed_days(df)
            trades = simulate(df, symbol, minutes, fine, days)
            if len(trades) and trades["side"].nunique() < 2:
                raise ValueError(f"{symbol} {label}: só operações de um lado. Auditar antes de seguir.")
            s = summarize(trades, days)
            morning = trades[trades["entry_time"].dt.time < MORNING_END] if len(trades) else trades
            afternoon = trades[trades["entry_time"].dt.time >= MORNING_END] if len(trades) else trades
            by_year = {str(y): _part(g) for y, g in trades.groupby(trades["entry_time"].dt.year)} if len(trades) else {}
            variants.append({"symbol": symbol, "label": label, "main": main, "period": [str(days[0].date()), str(days[-1].date())],
                             "audit": {**audit, "buy_share": float((trades["side"] == 1).mean()) if len(trades) else 0.0},
                             "summary": s, "morning": _part(morning), "afternoon": _part(afternoon), "by_year": by_year,
                             "_trades": trades})

    main = [v for v in variants if v["main"]]
    var_sr = float(np.var([v["summary"]["sharpe_daily"] for v in main], ddof=1))
    bench = expected_max_sharpe(len(main), var_sr)
    for v in variants:
        s = v["summary"]
        s["dsr"] = probabilistic_sharpe(s["sharpe_daily"], s["days"], s["skew"], s["kurtosis"], benchmark=bench) if v["main"] else None

    out_dir = REPORTS_DIR / "estudos" / f"{datetime.now():%Y%m%d-%H%M%S}_setup_s1"
    out_dir.mkdir(parents=True, exist_ok=True)
    for v in variants:
        name = f"trades_{v['symbol'][:3]}_{v['label'].split(' (')[0].replace(' ', '')}{'' if v['main'] else '_check'}.csv"
        v.pop("_trades").to_csv(out_dir / name, index=False)
    result = {"study": "setup_s1", "created": datetime.now().isoformat(timespec="seconds"),
              "stop_points": STOP_POINTS, "trials": len(main), "luck_benchmark_sharpe_daily": bench, "variants": variants}
    (out_dir / "report.json").write_text(json.dumps(result, indent=2, ensure_ascii=False, default=str), encoding="utf-8")
    (out_dir / "report.md").write_text(_markdown(result), encoding="utf-8")
    result["report_dir"] = str(out_dir)
    return result


def _brl(x: float) -> str:
    return f"R$ {x:,.0f}".replace(",", ".")


def _markdown(r: dict) -> str:
    lines = [
        "# Setup S1: médias 9/21 + recuo à VWAP (WIN e WDO)",
        "",
        f"Gerado em {r['created']}. Regras em `research/setups-do-usuario.md`. Holdout não usado. 1 contrato por operação.",
        "",
        "## Resultado",
        "",
        "| Ativo | Tempo | Período | Operações | Acerto | Empate | Média/op | Total | Sharpe | PSR | DSR |",
        "|---|---|---|---|---|---|---|---|---|---|---|",
    ]
    be = {"WIN": 157.5 / 305, "WDO": 2.74 / 4.5}
    for v in r["variants"]:
        s = v["summary"]
        dsr = "" if s["dsr"] is None else f"{s['dsr']:.0%}"
        lines.append(
            f"| {v['symbol'][:3]} | {v['label']} | {v['period'][0]} → {v['period'][1]} ({s['days']} dias) | {s['trades']} | "
            f"{s['win_rate']:.0%} | {be[v['symbol'][:3]]:.0%} | {s['avg_points']:+.1f} pts ({_brl(s['avg_brl'])}) | {_brl(s['total_brl'])} | "
            f"{s['sharpe']:+.2f} | {s['psr']:.0%} | {dsr} |")
    lines += [
        "",
        "- **Empate**: acerto mínimo para não perder dinheiro com o custo.",
        "- **PSR**: probabilidade de o Sharpe verdadeiro ser maior que zero. **DSR**: o mesmo, descontando a sorte de ter testado 4 versões.",
        "- A linha \"período do 1 min\" é só conferência: mesmo teste de 5 min, no período de 2026, com a saída checada minuto a minuto.",
        "",
        "## Manhã × tarde",
        "",
        "| Ativo | Tempo | Manhã: ops · acerto · média | Tarde: ops · acerto · média |",
        "|---|---|---|---|",
    ]
    for v in r["variants"]:
        m, a = v["morning"], v["afternoon"]
        lines.append(f"| {v['symbol'][:3]} | {v['label']} | {m['trades']} · {m['win_rate']:.0%} · {m['avg_points']:+.1f} pts | "
                     f"{a['trades']} · {a['win_rate']:.0%} · {a['avg_points']:+.1f} pts |")
    lines += ["", "## Como as operações terminaram", ""]
    for v in r["variants"]:
        reasons = " · ".join(f"{k} {p:.0%}" for k, p in v["summary"]["reasons"].items())
        lines.append(f"- {v['symbol'][:3]} {v['label']}: {reasons}")
    lines += ["", "## Por ano (testes principais)", ""]
    for v in r["variants"]:
        if v["main"] and v["by_year"]:
            ys = " · ".join(f"{y}: {p['trades']} ops, {p['win_rate']:.0%}, {p['avg_points']:+.1f} pts" for y, p in v["by_year"].items())
            lines.append(f"- {v['symbol'][:3]} {v['label']}: {ys}")
    lines += ["", "## Auditoria dos dados", ""]
    for v in r["variants"]:
        a = v["audit"]
        lines.append(f"- {v['symbol'][:3]} {v['label']}: {a['days_used']} de {a['days_total']} dias usados "
                     f"({a['excluded_partial']} incompletos, {a['excluded_gap']} com gap > {a['gap_cut_points']:.0f} pts). "
                     f"Compras: {a['buy_share']:.0%} das operações.")
    lines += [
        "",
        "## Limitações",
        "- Série contínua: as médias carregam o dia anterior; dias de rolagem com salto grande ficaram de fora.",
        "- 5 min no histórico longo: sem dados de 1 min antes de fev/2026, stop e alvo no mesmo candle de 5 min contam como stop.",
        "- Ordem limitada: assumimos execução quando o preço passa 1 tick além. Na vida real a fila pode não andar até você.",
        "- Emolumentos aproximados. Imposto (20% do lucro em day trade) não entra.",
    ]
    return "\n".join(lines) + "\n"
