"""Setup S8 (user and friend, 2026-12-27): what was left to test of the "PPI V" (Padrão V).

Sources: e-book "Padrão V - Herói ou Vilão", and four lessons sent by the friend
(YouTube 3mYwG_1-yeI, 2czEbn7f_hU, tis5h_dUNoE, xQnMpIa0wQ4, same method). The lessons
call the V a "mola de fundo" (price loses the previous bottom without fuel and turns)
and say that the test after it must come with LOW volume; then price is ready to rise.

Rules fixed BEFORE looking at any result, after counting signals only:
  V + range (e-book): the V of padrao_v.py (same legs). Then price stays at least
      RANGE_MIN minutes, on the same day, without giving back more than half of the
      second leg. A candle that closes above the range is the signal; a wick above it only
      raises the top. Counting showed a
      median range of about 40 minutes, like the drawing in the book.
      stop: 1 tick beyond the other side of the range (the book gives none).
  V + teste com pouco volume (lessons): the signals of S5 (test of up to 90%). Volume
      of the test = mean volume per candle from H1 to L2 divided by the mean of the fall
      H0 to L1. Low = at or below the median of the signals of that dataset. The other
      half is the control: if low volume matters, low must beat high.
      stop: 1 tick beyond the tip of the V, as in S5.
  every rule has its mirror for selling. Targets 1x and 2x the risk. Entry, hours
      (10:00 to 16:00), costs, exits and holdout as in S5.
  main test: 5 minutes, about 3 years, with legs of the same size in points as in the
      1-minute chart (6 / sqrt(5) candles). 1 minute, 7 months, is the replication.
  comparison: every trade copied to the same clock minute of a random day, same side
      and stop distance, DRAWS times.
Verdict per asset, rule and target: reprovado if 5 min net <= 0; aprovado if 5 min has
net > 0, t >= 2 on daily totals, beats 95% of the draws and 1 min is positive; else
inconclusivo. That is 8 verdicts: one t of 2 among them is expected now and then by luck.
Side reading, not a verdict: range breakout with a volumão (>= 250%) against without.
"""

import json
from datetime import datetime

import numpy as np
import pandas as pd

from quantlab.config import REPORTS_DIR
from quantlab.data import store
from quantlab.research import setup_s5
from quantlab.research.padrao_v import MAX_LEG2, MAX_PULL, SESSION, jump_starts, leg_size
from quantlab.research.setup_s3 import BIG, Dataset, _row, random_copy
from quantlab.research.setup_s4 import DRAWS, HEAD, _line, _summary, _versus, daily

RANGE_MIN = 20
MAX_WIDTH = 0.5
SEED = 21
LEG = {"M1": 6.0, "M5": 6 / 5 ** 0.5}
RULES = ["V + range", "V + teste com pouco volume"]
DATASETS = [("WIN$N", "M5"), ("WIN$N", "M1"), ("WDO$N", "M5"), ("WDO$N", "M1")]


def turns(h, l, c, leg, restart) -> dict:
    """{candle: V} known at that candle: a rising leg that started below the previous bottom.
    Same legs as padrao_v._find."""
    out, restart = {}, set(restart)
    pivots, way, hi, lo = [], 0, 0, 0
    for i in range(len(c)):
        if i in restart:
            pivots, way, hi, lo = [], 0, i, i
        if np.isnan(leg[i]):
            hi = lo = i
            continue
        if h[i] > h[hi]:
            hi = i
        if l[i] < l[lo]:
            lo = i
        if way >= 0 and i > hi and h[hi] - c[i] >= leg[i]:
            pivots.append(("H", hi))
            way, lo = -1, hi + 1 + int(np.argmin(l[hi + 1:i + 1]))
        elif way <= 0 and i > lo and c[i] - l[lo] >= leg[i]:
            pivots.append(("L", lo))
            way, hi = 1, lo + 1 + int(np.argmax(h[lo + 1:i + 1]))
            if len(pivots) >= 3 and l[lo] < l[pivots[-3][1]]:
                out[i] = {"L0": pivots[-3][1], "H0": pivots[-2][1], "L1": lo, "H1": hi}
    return out


def _find(h, l, c, leg, restart, day, bars: int) -> list[dict]:
    """Buy-side V followed by a range at the top of the second leg and its breakout."""
    new, restart, out, v = turns(h, l, c, leg, restart), set(restart), [], None
    for i in range(len(c)):
        if i in restart:
            v = None
        if v:
            bottom, first = l[v["L1"]], h[v["H0"]] - l[v["L1"]]
            v["ok"] = v["ok"] or c[i] > l[v["L0"]]
            low = l[v["H1"] + 1:i + 1].min()
            depth = (v["top"] - low) / (v["top"] - bottom)
            lasted = i - v["H1"] >= bars and day[v["H1"]] == day[i]
            if l[i] < bottom or depth > MAX_PULL or v["top"] - bottom > MAX_LEG2 * first:
                v = None
            elif c[i] > v["top"] and lasted and v["ok"] and depth <= MAX_WIDTH:
                out.append({**{k: v[k] for k in ("L0", "H0", "L1", "H1", "top")}, "L2": v["H1"] + 1 + int(np.argmin(l[v["H1"] + 1:i + 1])), "end": i})
                v = None
            elif h[i] > v["top"]:
                v["top"] = h[i]
                if not (lasted and depth <= MAX_WIDTH):
                    v["H1"] = i                                   # still climbing: the range starts over
        if i in new:
            v = new[i] | {"ok": c[i] > l[new[i]["L0"]], "top": h[new[i]["H1"]]}
    return out


def shapes(df: pd.DataFrame, step: int, leg_x: float, minutes: int = RANGE_MIN) -> pd.DataFrame:
    h, l, c = (df[k].to_numpy(float) for k in ("high", "low", "close"))
    leg, restart = leg_size(h, l, leg_x, SESSION // step), jump_starts(df)
    day = df.index.normalize().to_numpy()
    rows = [{"side": s, **v} for s, (a, b, x) in ((1, (h, l, c)), (-1, (-l, -h, -c))) for v in _find(a, b, x, leg, restart, day, minutes // step)]
    out = pd.DataFrame(rows, columns=["side", "L0", "H0", "L1", "H1", "L2", "end", "top"]).sort_values("end", ignore_index=True)
    return out.assign(stop_bar=out["L2"])


def test_volume(volume: np.ndarray, f: pd.DataFrame) -> np.ndarray:
    return np.array([volume[v.H1 + 1:v.L2 + 1].mean() / volume[v.H0 + 1:v.L1 + 1].mean() for v in f.itertuples()])


def signals(ds: Dataset, df: pd.DataFrame) -> dict:
    leg = LEG[ds.timeframe]
    pct = ds.pct.to_numpy()
    rng = shapes(df, ds.step, leg)
    test = setup_s5.shapes(df, ds.step, leg)
    test = test.assign(vol=test_volume(df["volume"].to_numpy(float), test))
    cut = float(test["vol"].median())
    return {"V + range": rng.assign(break_pct=pct[rng["end"]]), "V + teste com pouco volume": test[test["vol"] <= cut],
            "controle: teste com muito volume": test[test["vol"] > cut], "cut": cut}


def study(symbol: str, timeframe: str, draws: int = DRAWS) -> dict:
    ds, df = Dataset(symbol, timeframe), store.load(symbol, timeframe)
    pct, sig, rng = ds.pct.to_numpy(), signals(ds, df), np.random.default_rng(SEED)
    cut, targets, frames = sig.pop("cut"), {}, {}
    for m in (1, 2):
        rows, rand, splits = {}, {}, {}
        for name, f in sig.items():
            t = setup_s5.trades(ds, df, f, pct, m, keep=("break_pct",) if name == "V + range" else ("vol",))
            totals = t.groupby("day")["points"].sum().sort_values(ascending=False)
            rows[name] = _row(t, ds) | daily(t, len(ds.days)) | {"total": float(totals.sum()), "without5": float(totals.iloc[5:].sum())}
            if name in RULES:
                rand[name] = _summary([random_copy(ds, t, m, rng) for _ in range(draws)], rows[name])
                frames[name, m] = t
                year = t["day"].map(lambda d: d.year)
                parts = {"compra": t["side"] > 0, "venda": t["side"] < 0}
                if name == "V + range":
                    parts |= {"rompe com volumão": t["break_pct"] >= BIG, "rompe sem volumão": t["break_pct"] < BIG}
                if year.nunique() > 1:
                    parts |= {f"ano {y}": year == y for y in sorted(year.unique())}
                splits |= {f"{name}, {k}": _row(t[p], ds) for k, p in parts.items() if p.sum() > 1}
        targets[f"{m}:1"] = {"rows": rows, "random": rand, "splits": splits}
    return {"symbol": symbol, "timeframe": timeframe, "days_used": len(ds.days), "period": [str(min(ds.days)), str(max(ds.days))],
            "volume_cut": cut, "targets": targets, "frames": frames}


def verdict(m5: dict, m1: dict, rule: str, target: str) -> str:
    a, b = m5["targets"][target], m1["targets"][target]
    x = a["rows"][rule]
    if x["net"] <= 0:
        return "reprovado"
    ok = x["t_total"] >= 2 and a["random"][rule]["net"]["beaten"] >= 0.95 and b["rows"][rule]["net"] > 0
    return "aprovado" if ok else "inconclusivo"


def run() -> dict:
    from concurrent.futures import ProcessPoolExecutor
    with ProcessPoolExecutor(4) as pool:
        results = list(pool.map(study, *zip(*DATASETS)))
    out_dir = REPORTS_DIR / "estudos" / f"{datetime.now():%Y%m%d-%H%M%S}_setup_s8"
    out_dir.mkdir(parents=True, exist_ok=True)
    for r in results:
        for (rule, m), t in r.pop("frames").items():
            t.to_csv(out_dir / f"trades_{'range' if rule == RULES[0] else 'teste'}_{r['symbol'][:3]}_{r['timeframe']}_{m}x1.csv", index=False)
    by = {(r["symbol"][:3], r["timeframe"]): r for r in results}
    result = {"study": "setup_s8", "created": datetime.now().isoformat(timespec="seconds"),
              "verdict": {f"{a} · {k} · {t}": verdict(by[a, "M5"], by[a, "M1"], k, t) for a in ("WIN", "WDO") for k in RULES for t in ("1:1", "2:1")},
              "results": results}
    (out_dir / "report.json").write_text(json.dumps(result, indent=2, ensure_ascii=False, default=str), encoding="utf-8")
    (out_dir / "report.md").write_text(_markdown(result), encoding="utf-8")
    result["report_dir"] = str(out_dir)
    return result


def _markdown(r: dict) -> str:
    lines = ["# Setup S8: PPI V com range e com teste de pouco volume", "",
             f"Gerado em {r['created']}. Holdout não usado. Regras e critério em `setup_s8.py`, fixados antes de rodar.", "",
             "| Ativo, regra e alvo | Veredito |", "|---|---|", *[f"| {k} | {v} |" for k, v in r["verdict"].items()]]
    for x in r["results"]:
        lines += ["", f"## {x['symbol'][:3]} {x['timeframe']} · {x['period'][0]} → {x['period'][1]} ({x['days_used']} dias)", "",
                  f"Pouco volume no teste: até {x['volume_cut']:.2f} do volume médio da queda que formou o V."]
        for name, v in x["targets"].items():
            lines += ["", f"### Alvo {name}", "", *HEAD, *[_line(f"**{k}**" if k in RULES else k, s) for k, s in {**v["rows"], **v["splits"]}.items()], "",
                      *[f"- {k}: Sharpe {s['sharpe']:.2f}, t {s['t_total']:+.1f}, total {s['total']:+.1f} pts, sem os 5 melhores dias {s['without5']:+.1f}. Saídas: "
                        + ", ".join(f"{a} {p:.0%}" for a, p in s["reasons"].items()) + "." for k, s in v["rows"].items()], "",
                      "| Hora sorteada | Operações | Risco mediano | Acerto | Líquido (pts) | Líquido (R) | 30 min sem stop |", "|---|---|---|---|---|---|---|",
                      *[_versus(k, s) for k, s in v["random"].items()]]
    return "\n".join(lines) + "\n"
