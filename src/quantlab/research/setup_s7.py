"""Setup S7 (Fabrício Lorenz, TikTok video 7714473282229013766): inside bar in a pullback.

What the video says: asset above the 21 moving average, rising zigzag, so an uptrend;
stochastic oversold, below 25; an inside bar (lower high and higher low than the
previous candle). Buy when the inside bar's high is exceeded, stop below its low,
target twice the risk (the one he prefers). No asset, timeframe or result is given.

Rules fixed BEFORE looking at any result (2026-12-27), after counting signals only:
  taken literally (close above the average AND stochastic below 25 AND zigzag) there
      are 4 buys in 3 years on WIN 5 min, too few to test. The drawing shows price
      falling back to the average, so the trend is read from the average itself.
  principal: 21 simple average rising (above its previous value), last two confirmed
      tops and bottoms rising (2 candles each side), slow stochastic 14,3 below 25
      at the close of the inside bar.
  sem zigue-zague: the same without the zigzag (more signals, second reading).
  literal: close above the average, everything else as in principal. Shown only.
  controle: any inside bar, no context at all. If the context matters, beat this.
  every rule has its mirror for selling (the video only shows the buy).
  entry: stop order 1 tick above the inside bar, same day, dead when its low breaks.
      stop: 1 tick below the inside bar. Target: 2x the risk, entry slippage included.
  one trade at a time, no entry in the last 60 minutes, flat at the last candle.
      Costs, slippage, excluded days and holdout as in S3.
  5 minutes has no path inside the candle, so when the entry candle also shows the stop
      price we cannot know which came first. Main figure: it was a loss. "Otimista":
      a loss only if that candle also closed beyond the stop. The truth is in between.
      1 minute follows the per-second prices and needs no guess.
  comparison: every trade copied to the same clock minute of a random day, same side
      and stop distance, DRAWS times.
Second round (2026-12-27, asked by the user after the first result): the same rules on 10
and 15 minutes, candles built from the 5-minute ones. Fixed before running: same
criterion without the 1-minute condition. It is the 3rd and 4th timeframe tried, so
one approval here is a lead to follow, not a proof.
Verdict per asset, on principal: reprovado if 5 min net <= 0 even in "otimista";
aprovado if the pessimistic 5 min has net > 0, t >= 2 on daily totals, beats 95% of the
draws, and 1 min is positive; else inconclusivo.
"""

import json
from datetime import datetime

import numpy as np
import pandas as pd

from quantlab.config import REPORTS_DIR
from quantlab.research.setup_s3 import LAST_ENTRY_MIN, Dataset, candles, _drift, _exit, _fine, _oriented, _row, random_copy
from quantlab.research.setup_s4 import DRAWS, HEAD, _line, _summary, _versus, daily

MEAN, STOCH, SMOOTH, OVERSOLD, PIVOT = 21, 14, 3, 25, 2
TARGET = 2
SEED = 21
RULES = ["principal", "sem zigue-zague", "literal", "controle: inside bar sem contexto"]
DATASETS = [("WIN$N", "M5"), ("WIN$N", "M1"), ("WDO$N", "M5"), ("WDO$N", "M1")]
LONGER = [("WIN$N", "M10"), ("WIN$N", "M15"), ("WDO$N", "M10"), ("WDO$N", "M15")]


def _higher_pivots(x: pd.Series) -> pd.Series:
    """True while the last confirmed peak of x is above the one before it."""
    peak = pd.concat([x > x.shift(k) for k in range(1, PIVOT + 1)] + [x >= x.shift(-k) for k in range(1, PIVOT + 1)], axis=1).all(axis=1)
    p = x[peak]
    return (p > p.shift(1)).astype(float).reindex(x.index).shift(PIVOT).ffill().eq(1)


def context(df: pd.DataFrame) -> pd.DataFrame:
    h, l, c = (df[k].astype(float) for k in ("high", "low", "close"))
    mean = c.rolling(MEAN).mean()
    low, high = l.rolling(STOCH).min(), h.rolling(STOCH).max()
    stoch = (100 * (c - low) / (high - low).where(high > low)).rolling(SMOOTH).mean()
    top_up, bottom_down = _higher_pivots(h), _higher_pivots(-l)
    seen_top, seen_bottom = _seen(h), _seen(-l)
    day = pd.Series(df.index.normalize(), index=df.index)
    inside = (h < h.shift()) & (l > l.shift()) & (day == day.shift())
    out = pd.DataFrame({"mean": mean, "stoch": stoch}, index=df.index)
    for s, name in ((1, "buy"), (-1, "sell")):
        oversold = stoch < OVERSOLD if s > 0 else stoch > 100 - OVERSOLD
        slope, above = s * (mean - mean.shift()) > 0, s * (c - mean) > 0
        zigzag = (top_up & ~bottom_down if s > 0 else ~top_up & bottom_down) & seen_top & seen_bottom
        out[f"principal {name}"] = inside & slope & oversold & zigzag
        out[f"sem zigue-zague {name}"] = inside & slope & oversold
        out[f"literal {name}"] = inside & above & oversold & zigzag
        out[f"controle: inside bar sem contexto {name}"] = inside
    return out


def _seen(x: pd.Series) -> pd.Series:
    """At least two confirmed peaks exist."""
    peak = pd.concat([x > x.shift(k) for k in range(1, PIVOT + 1)] + [x >= x.shift(-k) for k in range(1, PIVOT + 1)], axis=1).all(axis=1)
    return peak.astype(int).cumsum().shift(PIVOT) >= 2


def fill(o, h, l, i: int, last: int, tick: float, fine=None):
    """(entry candle, entry price, path from the fill) of a stop order above candle i."""
    trigger = h[i] + tick
    if fine is not None:
        bar, px = fine
        a = int(np.searchsorted(bar, i + 1))
        hit = np.nonzero((px[a:] >= trigger) | (px[a:] < l[i]))[0]
        if not len(hit):
            return None
        a += int(hit[0])
        if px[a] < l[i] or bar[a] > last:
            return None
        return int(bar[a]), px[a] + tick, (bar[a:], px[a:])
    for k in range(i + 1, last + 1):
        if h[k] >= trigger:
            return k, max(o[k], trigger) + tick, None
        if l[k] < l[i]:
            return None
    return None


def day_trades(b: dict, signals: dict, tick: float, step: int, optimistic: bool = False) -> list[dict]:
    last, orders = len(b["open"]) - 1 - LAST_ENTRY_MIN // step, []
    for s in (1, -1):
        o, h, l, c = _oriented(b, s)
        fine = _fine(b, s)
        for i in np.nonzero(signals[s])[0]:
            f = fill(o, h, l, int(i), last, tick, fine)
            if f:
                orders.append((f[0], -int(i), s, f[1], f[2]))
    rows, free = [], 0
    for k, i, s, entry, path in sorted(orders, key=lambda x: x[:3]):
        if k < free:
            continue
        o, h, l, c = _oriented(b, s)
        stop = l[-i] - tick
        target = entry + TARGET * (entry - stop)
        if optimistic and path is None and l[k] <= stop < c[k]:
            l = l.copy()
            l[k] = c[k]
        px, x, reason = _exit(o, h, l, c, k, entry, stop, target, tick, path)
        rows.append({"side": s, "signal": -i, "bar": k, "exit_bar": x, "entry": entry, "stop": stop, "target": target,
                     "exit": px, "reason": reason, "c": c})
        free = x + 1
    return rows


def prepare(symbol: str, timeframe: str):
    ds, df = Dataset(symbol, timeframe), candles(symbol, timeframe)
    ctx = context(df)
    by_day = {d.date(): g for d, g in ctx.groupby(ctx.index.normalize()) if d.date() in ds.days}
    return ds, by_day


def simulate(ds: Dataset, by_day: dict, rule: str, optimistic: bool = False) -> pd.DataFrame:
    rows = []
    for d, b in ds.days.items():
        g = by_day[d]
        sig = {1: g[f"{rule} buy"].to_numpy(bool), -1: g[f"{rule} sell"].to_numpy(bool)}
        for t in day_trades(b, sig, ds.inst.tick_size, ds.step, optimistic):
            s, risk = t["side"], t["entry"] - t["stop"]
            points = t["exit"] - t["entry"] - ds.cost()
            rows.append({"day": d, "minute": int(b["min"][t["bar"]]), "signal_minute": int(b["min"][t["signal"]]),
                         "exit_minute": int(b["min"][t["exit_bar"]]), "side": s,
                         **{k: s * t[k] for k in ("entry", "stop", "target", "exit")}, "risk": risk, "reason": t["reason"],
                         "gross": points + ds.cost(), "points": points, "r": points / risk, **_drift(t["c"], t["bar"], t["entry"], ds.step)})
    return pd.DataFrame(rows)


def study(symbol: str, timeframe: str, draws: int = DRAWS) -> dict:
    ds, by_day = prepare(symbol, timeframe)
    n, rng = len(ds.days), np.random.default_rng(SEED)
    frames = {r: simulate(ds, by_day, r) for r in RULES}
    rows = {r: _row(t, ds) | daily(t, n) for r, t in frames.items() if len(t) > 1}
    t = frames["principal"]
    if timeframe != "M1":
        for r in RULES[:2]:
            o = simulate(ds, by_day, r, optimistic=True)
            rows[f"{r} (otimista)"] = _row(o, ds) | daily(o, n)
    totals = t.groupby("day")["points"].sum().sort_values(ascending=False)
    year = t["day"].map(lambda d: d.year)
    splits = {"principal, só compra (o vídeo)": t["side"] > 0, "principal, só venda": t["side"] < 0}
    if year.nunique() > 1:
        splits |= {f"principal, ano {y}": year == y for y in sorted(year.unique())}
    return {"symbol": symbol, "timeframe": timeframe, "days_used": n, "period": [str(min(ds.days)), str(max(ds.days))],
            "rows": rows, "splits": {k: _row(t[m], ds) for k, m in splits.items() if m.sum() > 1},
            "total": float(totals.sum()), "total_without_best5": float(totals.iloc[5:].sum()),
            "random": {r: _summary([random_copy(ds, frames[r], TARGET, rng) for _ in range(draws)], rows[r]) for r in RULES[:2]},
            "frames": frames}


def verdict(m5: dict, m1: dict | None = None) -> str:
    p = m5["rows"]["principal"]
    if m5["rows"]["principal (otimista)"]["net"] <= 0:
        return "reprovado"
    ok = p["net"] > 0 and p["t_total"] >= 2 and m5["random"]["principal"]["net"]["beaten"] >= 0.95 and (m1 is None or m1["rows"]["principal"]["net"] > 0)
    return "aprovado" if ok else "inconclusivo"


def run(datasets=DATASETS) -> dict:
    from concurrent.futures import ProcessPoolExecutor
    with ProcessPoolExecutor(4) as pool:
        results = list(pool.map(study, *zip(*datasets)))
    out_dir = REPORTS_DIR / "estudos" / f"{datetime.now():%Y%m%d-%H%M%S}_setup_s7"
    out_dir.mkdir(parents=True, exist_ok=True)
    for r in results:
        frames = r.pop("frames")
        for rule, name in (("principal", "principal"), ("sem zigue-zague", "sem_ziguezague")):
            frames[rule].to_csv(out_dir / f"trades_{name}_{r['symbol'][:3]}_{r['timeframe']}.csv", index=False)
    by = {(r["symbol"][:3], r["timeframe"]): r for r in results}
    result = {"study": "setup_s7", "created": datetime.now().isoformat(timespec="seconds"),
              "verdict": {a: verdict(by[a, "M5"], by[a, "M1"]) for a in ("WIN", "WDO")} if datasets is DATASETS
              else {f"{a} {t}": verdict(r) for (a, t), r in by.items()}, "results": results}
    (out_dir / "report.json").write_text(json.dumps(result, indent=2, ensure_ascii=False, default=str), encoding="utf-8")
    (out_dir / "report.md").write_text(_markdown(result), encoding="utf-8")
    result["report_dir"] = str(out_dir)
    return result


def _markdown(r: dict) -> str:
    lines = ["# Setup S7: inside bar no recuo da tendência", "",
             f"Gerado em {r['created']}. Holdout não usado. Regras e critério em `setup_s7.py`, fixados antes de rodar.", "",
             "**Veredito:** " + ", ".join(f"{k} {v}" for k, v in r["verdict"].items()) + "."]
    for x in r["results"]:
        lines += ["", f"## {x['symbol'][:3]} {x['timeframe']} · {x['period'][0]} → {x['period'][1]} ({x['days_used']} dias)", "", *HEAD,
                  *[_line(f"**{k}**" if k == "principal" else k, v) for k, v in {**x["rows"], **x["splits"]}.items()], "",
                  "Pelo total de cada dia: " + "; ".join(f"{k}: Sharpe {v['sharpe']:.2f}, t {v['t_total']:+.1f}" for k, v in x["rows"].items()) + ".", "",
                  f"Principal: total {x['total']:+.1f} pts, sem os 5 melhores dias {x['total_without_best5']:+.1f}. Saídas: "
                  + ", ".join(f"{k} {p:.0%}" for k, p in x["rows"]["principal"]["reasons"].items()) + ".", "",
                  "| Hora sorteada | Operações | Risco mediano | Acerto | Líquido (pts) | Líquido (R) | 30 min sem stop |", "|---|---|---|---|---|---|---|",
                  *[_versus(k, v) for k, v in x["random"].items()]]
    return "\n".join(lines) + "\n"
