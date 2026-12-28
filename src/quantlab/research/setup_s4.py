"""Setup S4 (user and friend, 2026-12-27): defense of the VWAP anchored at the "volumão".

Rules fixed BEFORE looking at any result:
  volumão: orange or red candle of S3 (volume >= 250% of the 60-candle average).
  line: VWAP of typical price (H+L+C)/3 starting at the volumão. A newer volumão
      replaces the older one (after its own candle is checked as a retest).
  retest: the first candle that touches the line coming from one side (previous
      close on that side), counting only candles whose next open is at least 10
      minutes after the volumão and not before 10:00.
  defense: that candle closes back on the side it came from. Enter at the next
      open: buy if price came from above, sell if from below. If the first retest
      does not hold, that volumão is spent. One entry per volumão.
  stop: 1 tick beyond the volumão's wick (low for buys, high for sells). If the
      entry is already beyond it, no trade.
  target: 1x the risk and 2x the risk, simulated separately.
  one trade at a time, entries until 60 min before the last candle, flat at the
  last candle, costs, excluded days, per-second exits and holdout as in S3.
  main test: WIN 1 minute. WIN 5 minutes (longer history) is a replication.

Second round (2026-12-27, asked by the user AFTER seeing the first result and two
example days): no entry after 16:00 (16:00 itself is allowed). An open trade still
runs to its target, stop or the end of the day. `until=None` gives the first round.

Third round (2026-12-27, motivated by hypotheses 001 and 007, which follow the
day): only with the day's direction. At the close of the candle that held, buy only
above the day's open, sell only below it. A retest against the day spends the
volumão. "contra" (only against the day) runs as the mirror check. Fixed before
running, a clear improvement means: "favor" beats "contra" in both timeframes and
both targets, and WIN 5 min 2:1 reaches t >= 2 on daily totals.

Fourth round (2026-12-27, asked by the user): fixed stop of 100 points and target of
400 points from the entry, instead of the wick stop. Everything else as in the
second round. The user said this is the last parameter.

Comparisons, each drawn DRAWS times to give a range instead of a single number:
  ordinary: same rule with the line anchored at ordinary candles (volume below
      150%), at the clock minutes of the volumões of a random other day.
  random time: every trade copied to the same clock minute of a random day, same
      side, same stop distance.
"""

import json
from datetime import datetime

import numpy as np
import pandas as pd

from quantlab.config import REPORTS_DIR
from quantlab.research.setup_s3 import (BIG, LAST_ENTRY_MIN, Dataset, _drift, _exit, _fine, _oriented, _row,
                                        random_copy)

WAIT_MIN = 10
FIRST_ENTRY = 600
UNTIL = 960
DRAWS = 100
SEED = 21
DATASETS = [("WIN$N", "M1"), ("WIN$N", "M5")]


def anchored_vwap(b: dict, a: int, end: int) -> np.ndarray:
    """VWAP of candles a..end, one value per candle."""
    s = slice(a, end + 1)
    typical = (b["high"][s] + b["low"][s] + b["close"][s]) / 3
    return np.cumsum(typical * b["volume"][s]) / np.cumsum(b["volume"][s])


def retests(b: dict, anchors, last_entry: int) -> list[dict]:
    """First valid retest of each anchor's line: anchor, candle, side, held."""
    out, n = [], len(b["close"])
    for j, a in enumerate(anchors):
        end = int(anchors[j + 1]) if j + 1 < len(anchors) else n - 1
        end = min(end, last_entry - 1)
        if end <= a:
            continue
        line, c = anchored_vwap(b, a, end), b["close"][a:end + 1]
        side = np.sign(c[:-1] - line[:-1])                        # where candle i-1 closed
        lo, hi = b["low"][a + 1:end + 1], b["high"][a + 1:end + 1]
        entry_min = b["min"][a + 2:end + 2]
        touch = ((side > 0) & (lo <= line[1:])) | ((side < 0) & (hi >= line[1:]))
        ok = touch & (entry_min >= FIRST_ENTRY) & (entry_min - b["min"][a] >= WAIT_MIN)
        hit = np.nonzero(ok)[0]
        if len(hit):
            k = int(hit[0])
            s = int(side[k])
            out.append({"anchor": int(a), "bar": a + 1 + k, "side": s, "line": float(line[k + 1]),
                        "held": bool(s * (c[k + 1] - line[k + 1]) > 0)})
    return out


def _simulate_day(ds: Dataset, d, b: dict, anchors, r_mult: float, until: int | None = UNTIL,
                  trend: str | None = None, stop_pts: float | None = None):
    tick, fee = ds.inst.tick_size, ds.cost()
    last = len(b["open"]) - 1 - LAST_ENTRY_MIN // ds.step
    if until is not None:
        last = min(last, int(np.searchsorted(b["min"], until, side="right")) - 1)
    found, rows, free = retests(b, anchors, last), [], 0
    for x in found:
        i, a, s = x["bar"] + 1, x["anchor"], x["side"]
        if not x["held"] or i < free:
            continue
        ahead = s * (b["close"][x["bar"]] - b["open"][0])
        if (trend == "favor" and ahead <= 0) or (trend == "contra" and ahead >= 0):
            continue
        o, h, l, c = _oriented(b, s)
        entry, stop = o[i] + tick, l[a] - tick
        if stop_pts:
            stop = entry - stop_pts
        risk = entry - stop
        if risk <= tick:
            continue
        px, k, reason = _exit(o, h, l, c, i, entry, stop, entry + r_mult * risk, tick, _fine(b, s))
        free = k + 1
        points = px - entry - fee
        rows.append({"day": d, "minute": int(b["min"][i]), "anchor_minute": int(b["min"][a]), "side": s,
                     "line": x["line"], "entry": s * entry, "stop": s * stop, "exit": s * px, "risk": risk,
                     "reason": reason, "gross": points + fee, "points": points, "r": points / risk,
                     "pct": b["pct"][a], **_drift(c, i, entry, ds.step)})
    return found, rows


def simulate(ds: Dataset, anchors: dict, r_mult: float, until: int | None = UNTIL,
                  trend: str | None = None, stop_pts: float | None = None):
    found, rows = [], []
    for d, b in ds.days.items():
        f, r = _simulate_day(ds, d, b, anchors[d], r_mult, until, trend, stop_pts)
        found += f
        rows += r
    return found, pd.DataFrame(rows)


def daily(t: pd.DataFrame, days: int) -> dict:
    """Sharpe and t of the total points per day, days without a trade count as zero."""
    d = t.groupby("day")["points"].sum().to_numpy() if len(t) else np.array([])
    d = np.r_[d, np.zeros(days - len(d))]
    ratio = d.mean() / d.std(ddof=1) if d.std() > 0 else 0.0
    return {"sharpe": float(ratio * 252 ** 0.5), "t_total": float(ratio * days ** 0.5)}


def big_anchors(ds: Dataset) -> dict:
    return {d: np.nonzero(b["pct"] >= BIG)[0] for d, b in ds.days.items()}


def ordinary_anchors(ds: Dataset, big: dict, rng) -> dict:
    names, out = list(ds.days), {}
    for d, b in ds.days.items():
        donor = names[rng.integers(len(names))]
        idx = np.searchsorted(b["min"], ds.days[donor]["min"][big[donor]])
        idx = np.unique(idx[idx < len(b["min"])])
        out[d] = idx[b["pct"][idx] < 150]
    return out


def _range(values, real: float) -> dict:
    v = np.asarray(values, float)
    return {"mean": float(v.mean()), "low": float(np.quantile(v, 0.05)), "high": float(np.quantile(v, 0.95)),
            "beaten": float((v < real).mean())}


def _summary(frames: list[pd.DataFrame], real: dict) -> dict:
    return {"n": float(np.mean([len(t) for t in frames])),
            "risk": float(np.mean([t["risk"].median() for t in frames])),
            "hit": _range([(t["points"] > 0).mean() for t in frames], real["hit"]),
            "net": _range([t["points"].mean() for t in frames], real["net"]),
            "avg_r": _range([t["r"].mean() for t in frames], real["avg_r"]),
            "m30": _range([t["m30"].mean() for t in frames], real["m30"])}


def study(symbol: str, timeframe: str, until: int | None = UNTIL, trend: str | None = None, stop_pts: float | None = None,
          target_pts: float | None = None, draws: int = DRAWS) -> dict:
    ds = Dataset(symbol, timeframe)
    big, rng = big_anchors(ds), np.random.default_rng(SEED)
    ordinary = [ordinary_anchors(ds, big, rng) for _ in range(draws)]
    targets, frames = {}, {}
    for r_mult in ((target_pts / stop_pts,) if stop_pts else (1, 2)):
        found, t = simulate(ds, big, r_mult, until, trend, stop_pts)
        real = _row(t, ds) | daily(t, len(ds.days))
        sims = [simulate(ds, a, r_mult, until, trend, stop_pts) for a in ordinary]
        held = float(np.mean([x["held"] for x in found]))
        if not targets:
            funnel = {"volumoes": int(sum(len(a) for a in big.values())), "retests": len(found),
                      "held": sum(x["held"] for x in found), "trades": len(t),
                      "hold_rate": held, "hold_ordinary": _range([np.mean([x["held"] for x in f]) for f, _ in sims], held)}
        year = t["day"].map(lambda d: d.year)
        wait = t["minute"] - t["anchor_minute"]
        cut = t["risk"].median()
        splits = {"compra": t["side"] > 0, "venda": t["side"] < 0,
                  "volumão laranja": t["pct"] < 350, "volumão vermelho": t["pct"] >= 350,
                  "volumão antes das 10h": t["anchor_minute"] < 600, "volumão 10h em diante": t["anchor_minute"] >= 600,
                  "entrada 10h-12h59": t["minute"] < 780, "entrada 13h em diante": t["minute"] >= 780,
                  "espera até 30 min": wait <= 30, "espera acima de 30 min": wait > 30,
                  f"risco até {cut:.0f} pts": t["risk"] <= cut, f"risco acima de {cut:.0f} pts": t["risk"] > cut}
        if year.nunique() > 1:
            splits |= {f"ano {y}": year == y for y in sorted(year.unique())}
        targets[f"{r_mult:g}:1"] = {"all": real, "ordinary": _summary([x for _, x in sims], real),
                                  "random": _summary([random_copy(ds, t, r_mult, rng) for _ in range(draws)], real),
                                  "splits": {k: _row(t[m], ds) for k, m in splits.items()}}
        frames[f"{r_mult:g}"] = t
    return {"symbol": symbol, "timeframe": timeframe, "funnel": funnel, "targets": targets, "frames": frames,
            "audit": {**ds.audit, "period": [str(min(ds.days)), str(max(ds.days))]}}


def run(until: int | None = UNTIL, trend: str | None = None, stop_pts: float | None = None,
        target_pts: float | None = None) -> dict:
    from concurrent.futures import ProcessPoolExecutor
    with ProcessPoolExecutor(2) as pool:
        results = list(pool.map(study, *zip(*DATASETS), [until] * len(DATASETS), [trend] * len(DATASETS),
                                *([v] * len(DATASETS) for v in (stop_pts, target_pts))))
    out_dir = REPORTS_DIR / "estudos" / f"{datetime.now():%Y%m%d-%H%M%S}_setup_s4"
    out_dir.mkdir(parents=True, exist_ok=True)
    for r in results:
        for m, t in r.pop("frames").items():
            t.to_csv(out_dir / f"trades_{r['symbol'][:3]}_{r['timeframe']}_alvo_{m}x1.csv", index=False)
    result = {"study": "setup_s4", "until": until, "trend": trend, "stop_pts": stop_pts, "target_pts": target_pts, "created": datetime.now().isoformat(timespec="seconds"), "results": results}
    (out_dir / "report.json").write_text(json.dumps(result, indent=2, ensure_ascii=False, default=str), encoding="utf-8")
    (out_dir / "report.md").write_text(_markdown(result), encoding="utf-8")
    result["report_dir"] = str(out_dir)
    return result


HEAD = ["| Grupo | Operações | Acerto | Risco mediano | Bruto (pts) | Líquido (pts) | Líquido (R) | Fator de lucro | t (dias) | 30 min sem stop (t) |",
        "|---|---|---|---|---|---|---|---|---|---|"]


def _line(name: str, r: dict) -> str:
    if r.get("n", 0) < 2:
        return f"| {name} | {r.get('n', 0)} | | | | | | | | |"
    return (f"| {name} | {r['n']} | {r['hit']:.0%} | {r['risk']:.0f} | {r['gross']:+.1f} | {r['net']:+.1f} | {r['avg_r']:+.2f} | "
            f"{r['pf']:.2f} | {r['t']:+.1f} | {r['m30']:+.1f} ({r['t30']:+.1f}) |")


def _versus(name: str, s: dict) -> str:
    def f(x, spec):
        return f"{x['mean']:{spec}} ({x['low']:{spec}} a {x['high']:{spec}}); superado em {x['beaten']:.0%}"
    return f"| {name} | {s['n']:.0f} | {s['risk']:.0f} | {f(s['hit'], '.0%')} | {f(s['net'], '+.1f')} | {f(s['avg_r'], '+.2f')} | {f(s['m30'], '+.1f')} |"


def _markdown(r: dict) -> str:
    lines = ["# Setup S4: defesa na VWAP ancorada no volumão", "",
             f"Gerado em {r['created']}. Holdout não usado. Regras em `setup_s4.py`. "
             + (f"Entradas das 10:00 às {r['until'] // 60:02d}:{r['until'] % 60:02d}." if r["until"] is not None else "Sem limite de horário à tarde.")
             + {"favor": " Só a favor da direção do dia.", "contra": " Só contra a direção do dia."}.get(r["trend"], "")
             + (f" Stop fixo de {r['stop_pts']:g} pontos e alvo de {r['target_pts']:g}." if r["stop_pts"] else ""), "",
             "- **R:** o risco, distância da entrada ao stop.",
             "- **Candle comum:** mesma regra com a VWAP nascendo em candles de volume normal, nos mesmos horários.",
             "- **Hora sorteada:** mesmo minuto do relógio, lado e stop, em um dia sorteado.",
             f"- Cada comparação foi sorteada {DRAWS} vezes: média (faixa de 90%) e em quantos sorteios o setup foi melhor. Só acima de ~95% chama atenção.",
             "- **t (dias):** usa a média das operações de cada dia; acima de ~2 é difícil ser acaso."]
    for x in r["results"]:
        f, a = x["funnel"], x["audit"]
        h = f["hold_ordinary"]
        lines += ["", f"## {x['symbol'][:3]} {x['timeframe']} · {a['period'][0]} → {a['period'][1]} ({a['days_used']} dias)", "",
                  f"{f['volumoes']} volumões → {f['retests']} com reteste válido → {f['held']} seguraram ({f['hold_rate']:.0%}) → {f['trades']} operações.",
                  f"Em candles comuns a VWAP segurou {h['mean']:.0%} (faixa {h['low']:.0%} a {h['high']:.0%})."]
        for name, v in x["targets"].items():
            lines += ["", f"### Alvo {name}", "", *HEAD, _line("**S4**", v["all"]), *[_line(k, s) for k, s in v["splits"].items()], "",
                      f"Pelo total de cada dia: Sharpe {v['all']['sharpe']:.2f}, t {v['all']['t_total']:+.1f} (é o t que vale para o bolso).", "",
                      "| Comparação | Operações | Risco mediano | Acerto | Líquido (pts) | Líquido (R) | 30 min sem stop |", "|---|---|---|---|---|---|---|",
                      _versus("Candle comum", v["ordinary"]), _versus("Hora sorteada", v["random"])]
    return "\n".join(lines) + "\n"
