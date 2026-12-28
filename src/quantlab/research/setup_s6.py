"""Setup S6 (Aegis Traders, TikTok video 7720323109751901460): retest of the first 15 minutes.

What the video says: wait for the first 15-minute candle to close and mark its high
and low; do not enter on the breakout, wait for price to break and come back to
test; enter on the test; stop on the other side of the range; target twice its size;
stay out when the range is larger than the stop you accept that day. It shows no results.

Rules fixed BEFORE looking at any result (2026-12-27). What the video leaves open is ours:
  range: high and low from 09:00 to 09:15. Days whose first trade comes after 09:04 are skipped.
  breakout: the first candle that CLOSES outside the range sets the side of the day.
  test: limit order at the broken edge, valid from the next candle. Filled only if
      price trades 1 tick through it. One trade per day.
  stop: 1 tick beyond the other side. Target: entry plus 2x the range.
  no range filter, because the video gives no number; large and small ranges are a split.
  no entry in the last 60 minutes, flat at the last candle. Costs, slippage, excluded
      days and holdout as in S3. If stop and target share a candle, the stop wins.
  main test: 5 minutes (about 3 years), WIN and WDO. 1 minute (7 months, per-second
      exits) is the replication.
  measurement fix after the first run (rules unchanged): the first version asked for a
      candle at exactly 09:00, but the opening auction often ends at 09:01 or 09:02, so
      half of the WIN 1-minute days were lost. The 5-minute runs were not affected.
  comparison: every trade copied to the same clock minute of a random day, same side
      and stop distance, DRAWS times.
Verdict per asset: aprovado if 5 min has net > 0, t >= 2 on daily totals, beats 95% of
the draws and 1 min is also positive; reprovado if 5 min net <= 0; else inconclusivo.
"""

import json
from datetime import datetime

import numpy as np
import pandas as pd

from quantlab.config import REPORTS_DIR
from quantlab.research.setup_s3 import LAST_ENTRY_MIN, Dataset, _drift, _exit, _fine, _oriented, _row, random_copy
from quantlab.research.setup_s4 import DRAWS, HEAD, _line, _summary, _versus, daily

LATEST_OPEN, RANGE_END = 544, 555
TARGET = 2
SEED = 21
DATASETS = [("WIN$N", "M5"), ("WIN$N", "M1"), ("WDO$N", "M5"), ("WDO$N", "M1")]


def day_trade(b: dict, tick: float, step: int):
    """(status, trade). Status says why a day had no trade."""
    n = int(np.searchsorted(b["min"], RANGE_END))
    if b["min"][0] > LATEST_OPEN:
        return "abertura fora das 09:00", None
    last = len(b["open"]) - 1 - LAST_ENTRY_MIN // step
    top, bottom = b["high"][:n].max(), b["low"][:n].min()
    out = np.nonzero((b["close"][n:last] > top) | (b["close"][n:last] < bottom))[0]
    if not len(out):
        return "não rompeu", None
    k = n + int(out[0])
    s = 1 if b["close"][k] > top else -1
    o, h, l, c = _oriented(b, s)
    level, other = (top, bottom) if s > 0 else (-bottom, -top)
    hit = np.nonzero(l[k + 1:last + 1] <= level - tick)[0]
    if not len(hit):
        return "rompeu e não voltou", None
    i = k + 1 + int(hit[0])
    entry, stop = min(o[i], level), other - tick
    if entry <= stop:
        return "abriu além do stop", None
    target = entry + TARGET * (top - bottom)
    px, x, reason = _exit(o, h, l, c, i, entry, stop, target, tick, _fine(b, s), level - tick)
    return "operou", {"side": s, "break_bar": k, "bar": i, "exit_bar": x, "top": top, "bottom": bottom, "entry": entry,
                      "stop": stop, "target": target, "exit": px, "reason": reason, "c": c}


def simulate(ds: Dataset) -> tuple[pd.DataFrame, dict]:
    rows, why = [], {}
    for d, b in ds.days.items():
        status, t = day_trade(b, ds.inst.tick_size, ds.step)
        why[status] = why.get(status, 0) + 1
        if t is None:
            continue
        s, risk = t["side"], t["entry"] - t["stop"]
        points = t["exit"] - t["entry"] - ds.cost()
        rows.append({"day": d, "minute": int(b["min"][t["bar"]]), "break_minute": int(b["min"][t["break_bar"]]),
                     "exit_minute": int(b["min"][t["exit_bar"]]), "side": s, "top": t["top"], "bottom": t["bottom"],
                     **{k: s * t[k] for k in ("entry", "stop", "target", "exit")}, "risk": risk, "reason": t["reason"],
                     "gross": points + ds.cost(), "points": points, "r": points / risk, **_drift(t["c"], t["bar"], t["entry"], ds.step)})
    return pd.DataFrame(rows), why


def study(symbol: str, timeframe: str, draws: int = DRAWS) -> dict:
    ds = Dataset(symbol, timeframe)
    t, why = simulate(ds)
    rng = np.random.default_rng(SEED)
    real = _row(t, ds) | daily(t, len(ds.days))
    year, cut = t["day"].map(lambda d: d.year), t["risk"].median()
    totals = t.groupby("day")["points"].sum().sort_values(ascending=False)
    splits = {"compra": t["side"] > 0, "venda": t["side"] < 0,
              f"faixa pequena (risco até {cut:g})": t["risk"] <= cut, f"faixa grande (acima de {cut:g})": t["risk"] > cut,
              "entrada até 10h": t["minute"] < 600, "entrada depois das 10h": t["minute"] >= 600}
    if year.nunique() > 1:
        splits |= {f"ano {y}": year == y for y in sorted(year.unique())}
    return {"symbol": symbol, "timeframe": timeframe, "days": why, "all": real,
            "total": float(totals.sum()), "total_without_best5": float(totals.iloc[5:].sum()),
            "random": _summary([random_copy(ds, t, TARGET, rng) for _ in range(draws)], real),
            "splits": {k: _row(t[m], ds) for k, m in splits.items()}, "frame": t,
            "audit": {**ds.audit, "period": [str(min(ds.days)), str(max(ds.days))]}}


def verdict(m5: dict, m1: dict) -> str:
    if m5["all"]["net"] <= 0:
        return "reprovado"
    ok = m5["all"]["t_total"] >= 2 and m5["random"]["net"]["beaten"] >= 0.95 and m1["all"]["net"] > 0
    return "aprovado" if ok else "inconclusivo"


def run() -> dict:
    from concurrent.futures import ProcessPoolExecutor
    with ProcessPoolExecutor(4) as pool:
        results = list(pool.map(study, *zip(*DATASETS)))
    out_dir = REPORTS_DIR / "estudos" / f"{datetime.now():%Y%m%d-%H%M%S}_setup_s6"
    out_dir.mkdir(parents=True, exist_ok=True)
    for r in results:
        r.pop("frame").to_csv(out_dir / f"trades_{r['symbol'][:3]}_{r['timeframe']}.csv", index=False)
    by = {(r["symbol"][:3], r["timeframe"]): r for r in results}
    result = {"study": "setup_s6", "created": datetime.now().isoformat(timespec="seconds"),
              "verdict": {a: verdict(by[a, "M5"], by[a, "M1"]) for a in ("WIN", "WDO")}, "results": results}
    (out_dir / "report.json").write_text(json.dumps(result, indent=2, ensure_ascii=False, default=str), encoding="utf-8")
    (out_dir / "report.md").write_text(_markdown(result), encoding="utf-8")
    result["report_dir"] = str(out_dir)
    return result


def _markdown(r: dict) -> str:
    lines = ["# Setup S6: reteste da faixa dos primeiros 15 minutos", "",
             f"Gerado em {r['created']}. Holdout não usado. Regras e critério em `setup_s6.py`, fixados antes de rodar.", "",
             "**Veredito:** " + ", ".join(f"{k} {v}" for k, v in r["verdict"].items()) + ".", "",
             f"- **Hora sorteada:** mesmo minuto, lado e stop em um dia sorteado, {DRAWS} vezes: média (faixa de 90%)."]
    for x in r["results"]:
        a, s = x["audit"], x["all"]
        lines += ["", f"## {x['symbol'][:3]} {x['timeframe']} · {a['period'][0]} → {a['period'][1]} ({a['days_used']} dias)", "",
                  "Dias: " + ", ".join(f"{k} {v}" for k, v in x["days"].items()) + ".", "", *HEAD,
                  _line("**S6**", s), *[_line(k, v) for k, v in x["splits"].items()], "",
                  f"Pelo total de cada dia: Sharpe {s['sharpe']:.2f}, t {s['t_total']:+.1f}. Total {x['total']:+.1f} pts, sem os 5 melhores dias "
                  f"{x['total_without_best5']:+.1f}. Saídas: " + ", ".join(f"{k} {p:.0%}" for k, p in s["reasons"].items()) + ".", "",
                  "| Comparação | Operações | Risco mediano | Acerto | Líquido (pts) | Líquido (R) | 30 min sem stop |", "|---|---|---|---|---|---|---|",
                  _versus("Hora sorteada", x["random"])]
    return "\n".join(lines) + "\n"
