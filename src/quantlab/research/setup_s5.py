"""Setup S5 (user and friend, 2026-12-27): the "Padrão V" with a retest of up to 90%.

The shape comes from `padrao_v.py`, with the values it had when the 12 example
charts were drawn. The friend had not reviewed them yet: the user asked to run it
with our own definition. Rules fixed BEFORE looking at any result:
  entry: open of the candle after the signal, 1 tick worse. Same hours as S4,
      10:00 to 16:00, and never in the last 60 minutes of the session.
  stop: 1 tick beyond the tip of the V. Target: 1x and 2x the risk, separately.
  one trade at a time, flat at the last candle, costs, excluded days, per-second
  exits at 1 minute and holdout as in S3.
  main test: WIN 1 minute. WIN 5 minutes (longer history) is the replication, with
  the same rules counted in its own candles.
  comparison: every trade copied to the same clock minute of a random day, same
  side and stop distance, drawn DRAWS times.
Verdict, also fixed before running, for each target:
  aprovado: net above zero in both timeframes, t >= 2 on daily totals in at least
      one of them, and better than 95% of the random draws in at least one.
  reprovado: net at or below zero in either timeframe.
  otherwise inconclusivo.
Side question from the e-books: is a V with a "volumão" (>= 250%) within TIP_BARS
candles of the tip better than a V without one? Read as a split, not as a new setup.
"""

import json
from datetime import datetime

import numpy as np
import pandas as pd

from quantlab.config import REPORTS_DIR
from quantlab.data import store
from quantlab.research.padrao_v import LEG_X, SESSION, detect, jump_starts
from quantlab.research.setup_s3 import BIG, LAST_ENTRY_MIN, Dataset, _drift, _exit, _fine, _oriented, _row, random_copy
from quantlab.research.setup_s4 import DRAWS, FIRST_ENTRY, HEAD, UNTIL, _line, _summary, _versus, daily

SEED = 21
TIP_BARS = 3
DATASETS = [("WIN$N", "M1"), ("WIN$N", "M5")]


def shapes(df: pd.DataFrame, step: int, leg_x: float = LEG_X) -> pd.DataFrame:
    f = detect(df, leg_x, restart=jump_starts(df), session=SESSION // step)
    return f[f["status"] == "sinal"].astype({"L2": int})


def trades(ds: Dataset, df: pd.DataFrame, found: pd.DataFrame, pct: np.ndarray, r_mult: float, keep=()) -> pd.DataFrame:
    """The stop goes beyond the tip of the V, or beyond candle `stop_bar` when the shape has one."""
    tick, fee, rows = ds.inst.tick_size, ds.cost(), []
    day = df.index.normalize()
    start = pd.Series(np.arange(len(df)), index=day).groupby(level=0).first()
    low, high = df["low"].to_numpy(float), df["high"].to_numpy(float)
    free = -1
    for v in found.itertuples():
        d = day[v.end]
        b = ds.days.get(d.date())
        if b is None:
            continue
        i = v.end - int(start[d]) + 1
        last = len(b["open"]) - 1 - LAST_ENTRY_MIN // ds.step
        if i > last or not FIRST_ENTRY <= b["min"][i] <= UNTIL or v.end + 1 <= free:
            continue
        s = v.side
        o, h, l, c = _oriented(b, s)
        at = getattr(v, "stop_bar", v.L1)
        entry, stop = o[i] + tick, (low[at] if s > 0 else -high[at]) - tick
        risk = entry - stop
        if risk <= tick:
            continue
        px, k, reason = _exit(o, h, l, c, i, entry, stop, entry + r_mult * risk, tick, _fine(b, s))
        free = int(start[d]) + k
        points = px - entry - fee
        tip = pct[max(0, v.L1 - TIP_BARS):min(v.end, v.L1 + TIP_BARS) + 1]
        rows.append({"day": d.date(), "minute": int(b["min"][i]), "exit_minute": int(b["min"][k]), "side": s, "entry": s * entry,
                     "stop": s * stop, "target": s * (entry + r_mult * risk), "exit": s * px, "risk": risk, "reason": reason,
                     "gross": points + fee, "points": points, "r": points / risk, "big_tip": bool(np.nanmax(tip) >= BIG),
                     "two_days": bool(day[v.L0] != d), **{q: str(df.index[getattr(v, q)]) for q in ("L0", "H0", "L1", "H1", "L2")},
                     **{q: getattr(v, q) for q in keep},
                     **_drift(c, i, entry, ds.step)})
    return pd.DataFrame(rows)


def study(symbol: str, timeframe: str, draws: int = DRAWS) -> dict:
    ds, df = Dataset(symbol, timeframe), store.load(symbol, timeframe)
    found, pct = shapes(df, ds.step), ds.pct.to_numpy()
    rng = np.random.default_rng(SEED)
    targets, frames = {}, {}
    for r_mult in (1, 2):
        t = trades(ds, df, found, pct, r_mult)
        real = _row(t, ds) | daily(t, len(ds.days))
        year = t["day"].map(lambda d: d.year)
        cut = t["risk"].median()
        splits = {"compra": t["side"] > 0, "venda": t["side"] < 0,
                  "com volumão na ponta": t["big_tip"], "sem volumão na ponta": ~t["big_tip"],
                  "V no mesmo dia": ~t["two_days"], "V de dois dias ou mais": t["two_days"],
                  f"risco até {cut:.0f} pts": t["risk"] <= cut, f"risco acima de {cut:.0f} pts": t["risk"] > cut}
        if year.nunique() > 1:
            splits |= {f"ano {y}": year == y for y in sorted(year.unique())}
        targets[f"{r_mult}:1"] = {"all": real, "random": _summary([random_copy(ds, t, r_mult, rng) for _ in range(draws)], real),
                                  "splits": {k: _row(t[m], ds) for k, m in splits.items()}}
        frames[str(r_mult)] = t
    return {"symbol": symbol, "timeframe": timeframe, "signals": len(found), "targets": targets, "frames": frames,
            "audit": {**ds.audit, "period": [str(min(ds.days)), str(max(ds.days))]}}


def verdict(results: list[dict], target: str) -> str:
    v = [r["targets"][target] for r in results]
    if any(x["all"]["net"] <= 0 for x in v):
        return "reprovado"
    strong = any(x["all"]["t_total"] >= 2 for x in v) and any(x["random"]["net"]["beaten"] >= 0.95 for x in v)
    return "aprovado" if strong else "inconclusivo"


def run() -> dict:
    from concurrent.futures import ProcessPoolExecutor
    with ProcessPoolExecutor(2) as pool:
        results = list(pool.map(study, *zip(*DATASETS)))
    out_dir = REPORTS_DIR / "estudos" / f"{datetime.now():%Y%m%d-%H%M%S}_setup_s5"
    out_dir.mkdir(parents=True, exist_ok=True)
    for r in results:
        for m, t in r.pop("frames").items():
            t.to_csv(out_dir / f"trades_{r['symbol'][:3]}_{r['timeframe']}_alvo_{m}x1.csv", index=False)
    result = {"study": "setup_s5", "created": datetime.now().isoformat(timespec="seconds"),
              "verdict": {k: verdict(results, k) for k in ("1:1", "2:1")}, "results": results}
    (out_dir / "report.json").write_text(json.dumps(result, indent=2, ensure_ascii=False, default=str), encoding="utf-8")
    (out_dir / "report.md").write_text(_markdown(result), encoding="utf-8")
    result["report_dir"] = str(out_dir)
    return result


def _markdown(r: dict) -> str:
    lines = ["# Setup S5: Padrão V com reteste de até 90%", "",
             f"Gerado em {r['created']}. Holdout não usado. Regras e critério em `setup_s5.py`, fixados antes de rodar.", "",
             "**Veredito:** " + ", ".join(f"alvo {k} {v}" for k, v in r["verdict"].items()) + ".", "",
             "- **R:** o risco, distância da entrada ao stop (1 tick além da ponta do V).",
             f"- **Hora sorteada:** mesmo minuto, lado e stop em um dia sorteado, {DRAWS} vezes: média (faixa de 90%).",
             "- O amigo ainda não tinha avaliado os desenhos: esta é a nossa definição de V."]
    for x in r["results"]:
        a = x["audit"]
        lines += ["", f"## {x['symbol'][:3]} {x['timeframe']} · {a['period'][0]} → {a['period'][1]} ({a['days_used']} dias)"]
        for name, v in x["targets"].items():
            lines += ["", f"### Alvo {name}", "", *HEAD, _line("**S5**", v["all"]), *[_line(k, s) for k, s in v["splits"].items()], "",
                      f"Pelo total de cada dia: Sharpe {v['all']['sharpe']:.2f}, t {v['all']['t_total']:+.1f}. Saídas: "
                      + ", ".join(f"{k} {p:.0%}" for k, p in v["all"]["reasons"].items()) + ".", "",
                      "| Comparação | Operações | Risco mediano | Acerto | Líquido (pts) | Líquido (R) | 30 min sem stop |", "|---|---|---|---|---|---|---|",
                      _versus("Hora sorteada", v["random"])]
    return "\n".join(lines) + "\n"
