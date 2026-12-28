"""Setup S9 (user, 2026-12-27): the PPI V as its authors draw it ("mola", later "armadilha").

S5 and S8 used our own guess of the shape. This one comes from the course the friend's
videos belong to (channel of the same uploader) and from the charts printed in the e-book:
  waves    lesson 22, 2h52, 3h26 and 3h34: 1-minute chart, a wave turns after 15 ticks
           (the default; the teachers also use 5 and 10). Checked on the e-book chart of
           14/03/2018: turning after 75 points measured on CLOSES repeats 97% of the
           colours of their volume histogram, with the same 19 turns. The average candle
           there had 55.7 points, so a wave is LEG = 75 / 55.7 average candles. That
           ratio, not the 75 points, is what we carry to today and to the dollar.
  line     "ponto de controle": the bottom of the wave that is lost (here the lowest of
           the last LOOK falling waves, wicks included).
  no fuel  lesson 11, 10m50: beyond the previous top with 50% to 70% less volume. The two
           examples of lesson 13 have 73% and 75% less. Volume of the wave that breaks
           the line, up to its extreme, against the largest of the last LOOK falling waves.
  trap     lesson 22, 2h53: buy when price is back above the line (a candle closes there),
           stop below the tip, target the bottom of the wave before (the line above).
  test     lesson 22, 4h38: after the trap, a falling wave with less volume than the one
           before turns up. The e-book: it may give back up to 90%. Stop below the tip.
Ours, because they give no number: LOOK, the smallest test (1/3), the return must happen
before another falling wave ends, same day, entries from 10:00 to 16:00 (user), the
target of the lesson only when it pays at least the risk (the friend: "pelo menos 1x1").

Rules fixed BEFORE any result, after counting signals only. Sells are the mirror.
Costs, exits, excluded days and holdout as in S3. Entry at the open after the signal.
  main test: 1 minute, their chart. 5 minutes, about 3 years, with waves of the same
      number of its own candles, is the replication.
Verdict per asset, entry and target: reprovado if 1 min net <= 0; aprovado if 1 min has
net > 0, t >= 2 on daily totals, beats 95% of the draws and 5 min is positive; else
inconclusivo. Control: the same traps WITHOUT the fall in volume. If their reading of
volume matters, the trap must beat the control.
"""

import json
from datetime import datetime

import numpy as np
import pandas as pd

from quantlab.config import REPORTS_DIR
from quantlab.data import store
from quantlab.research.padrao_v import MAX_PULL, MIN_PULL, SESSION, jump_starts, leg_size
from quantlab.research.setup_s3 import LAST_ENTRY_MIN, Dataset, _drift, _exit, _fine, _oriented, _row
from quantlab.research.setup_s4 import DRAWS, FIRST_ENTRY, HEAD, UNTIL, _line, _summary, _versus, daily

LEG = 75 / 55.7
LOOK = 3
FUEL = 0.5
SEED = 21
TRAP, TEST, CONTROL = "armadilha", "teste de oferta", "controle: rompe com volume"
TARGETS = {TRAP: ("aula", "1:1", "2:1"), TEST: ("1:1", "2:1"), CONTROL: ("aula", "1:1", "2:1")}
DATASETS = [("WIN$N", "M1"), ("WDO$N", "M1"), ("WIN$N", "M5"), ("WDO$N", "M5")]


def _find(h, l, c, volume, leg, restart, day) -> list[dict]:
    """Buy-side signals on oriented arrays, each known at the close of candle `end`."""
    out, restart, total = [], set(restart), np.r_[0.0, np.cumsum(volume)]
    vol = lambda a, b: total[b + 1] - total[a + 1]                 # after candle a, up to b
    falls, way, hi, lo, top, trap, live = [], 0, 0, 0, None, None, None

    for i in range(len(c)):
        if i in restart or np.isnan(leg[i]):
            falls, way, hi, lo, top, trap, live = [], 0, i, i, None, None, None
            continue
        if c[i] > c[hi]:
            hi = i
        if c[i] < c[lo]:
            lo = i
        turned = None
        if way >= 0 and i > hi and c[hi] - c[i] >= leg[i]:
            way, top = -1, hi
            lo = hi + 1 + int(np.argmin(c[hi + 1:i + 1]))
            trap = None                                            # a new falling wave: the old break is over
        elif way <= 0 and i > lo and c[i] - c[lo] >= leg[i]:
            if top is not None:
                turned = {"top": top, "bottom": lo, "low": l[top + 1:lo + 1].min(), "volume": vol(top, lo)}
            way = 1
            hi = lo + 1 + int(np.argmax(c[lo + 1:i + 1]))

        past = falls[-LOOK:]
        if way < 0 and trap is None and len(past) == LOOK:
            line = min(f["low"] for f in past)
            if l[top + 1:i + 1].min() < line:
                before = min(past, key=lambda f: f["low"])
                trap = {"line": line, "ref": max(f["volume"] for f in past), "L0": before["top"] + 1 + int(np.argmin(l[before["top"] + 1:before["bottom"] + 1])),
                        "H0": top, "above": sorted(f["low"] for f in past if f["low"] > line), "done": False}
        if trap and not trap["done"]:
            if c[i] > trap["line"]:
                tip = trap["H0"] + 1 + int(np.argmin(l[trap["H0"] + 1:i + 1]))
                end = trap["H0"] + 1 + int(np.argmin(c[trap["H0"] + 1:i + 1]))
                fuel = vol(trap["H0"], end) / trap["ref"]
                trap["done"] = True
                if day[tip] == day[i]:
                    s = {"L0": trap["L0"], "H0": trap["H0"], "L1": tip, "line": trap["line"], "above": trap["above"], "fuel": fuel}
                    out.append({**s, "rule": TRAP if fuel <= FUEL else CONTROL, "H1": i, "L2": i, "end": i})
                    live = {**s, "volume": vol(trap["H0"], end)} if fuel <= FUEL else None
        if live and (l[i] < l[live["L1"]] or day[i] != day[live["L1"]]):
            live = None
        if turned:
            if live and turned["top"] > live["L1"]:
                H1 = live["L1"] + 1 + int(np.argmax(h[live["L1"] + 1:turned["bottom"] + 1]))
                L2 = turned["top"] + 1 + int(np.argmin(l[turned["top"] + 1:turned["bottom"] + 1]))
                pull = (h[H1] - l[L2]) / (h[H1] - l[live["L1"]])
                if H1 < L2 and MIN_PULL <= pull <= MAX_PULL and turned["volume"] < live["volume"]:
                    out.append({k: live[k] for k in ("L0", "H0", "L1", "line", "above", "fuel")} | {"rule": TEST, "H1": H1, "L2": L2, "end": i})
                    live = None
            falls.append(turned)
    return out


def shapes(df: pd.DataFrame, step: int, leg=None) -> pd.DataFrame:
    h, l, c, v = (df[k].to_numpy(float) for k in ("high", "low", "close", "volume"))
    leg = leg_size(h, l, LEG, SESSION // step) if leg is None else np.full(len(c), float(leg))
    day, restart = df.index.normalize().to_numpy(), jump_starts(df) if len(df) > 5000 else []
    rows = [{"side": s, **x} for s, (a, b, z) in ((1, (h, l, c)), (-1, (-l, -h, -c))) for x in _find(a, b, z, v, leg, restart, day)]
    cols = ["side", "L0", "H0", "L1", "line", "above", "fuel", "rule", "H1", "L2", "end"]
    return pd.DataFrame(rows, columns=cols).sort_values("end", ignore_index=True)


def _target(entry: float, risk: float, above: list, kind: str) -> float | None:
    if kind == "aula":
        return next((p for p in above if p - entry >= risk), None)
    return entry + int(kind[0]) * risk


def entries(ds: Dataset, df: pd.DataFrame, f: pd.DataFrame, kind: str) -> list[dict]:
    """Signals that become an order, before looking at what happened next."""
    tick, out, day = ds.inst.tick_size, [], df.index.normalize()
    start = pd.Series(np.arange(len(df)), index=day).groupby(level=0).first()
    low, high = df["low"].to_numpy(float), df["high"].to_numpy(float)
    for v in f.itertuples():
        d = day[v.end]
        b = ds.days.get(d.date())
        if b is None:
            continue
        i = v.end - int(start[d]) + 1
        if i > len(b["open"]) - 1 - LAST_ENTRY_MIN // ds.step or not FIRST_ENTRY <= b["min"][i] <= UNTIL:
            continue
        s = v.side
        entry = s * b["open"][i] + tick
        stop = (low[v.L1] if s > 0 else -high[v.L1]) - tick
        target = _target(entry, entry - stop, v.above, kind)
        if entry - stop > tick and target is not None:
            out.append({"v": v, "day": d.date(), "i": i, "entry": entry, "stop": stop, "target": target})
    return out


def trades(ds: Dataset, df: pd.DataFrame, f: pd.DataFrame, kind: str) -> pd.DataFrame:
    tick, fee, rows, free = ds.inst.tick_size, ds.cost(), [], (None, -1)
    for e in entries(ds, df, f, kind):
        v, b, i = e["v"], ds.days[e["day"]], e["i"]
        if free[0] == e["day"] and i <= free[1]:                   # one trade at a time
            continue
        s, (o, h, l, c) = v.side, _oriented(b, v.side)
        px, k, reason = _exit(o, h, l, c, i, e["entry"], e["stop"], e["target"], tick, _fine(b, s))
        free, risk, points = (e["day"], k), e["entry"] - e["stop"], px - e["entry"] - fee
        rows.append({"day": e["day"], "minute": int(b["min"][i]), "exit_minute": int(b["min"][k]), "side": s, "entry": s * e["entry"],
                     "stop": s * e["stop"], "target": s * e["target"], "exit": s * px, "risk": risk, "reward": (e["target"] - e["entry"]) / risk,
                     "reason": reason, "gross": points + fee, "points": points, "r": points / risk, "fuel": v.fuel, "line": s * v.line,
                     **{q: str(df.index[getattr(v, q)]) for q in ("L0", "H0", "L1", "H1", "L2")}, **_drift(c, i, e["entry"], ds.step)})
    return pd.DataFrame(rows)


def random_copy(ds: Dataset, t: pd.DataFrame, rng) -> pd.DataFrame:
    """Same clock minute, side, stop and target distances on a random day."""
    tick, fee, rows, names = ds.inst.tick_size, ds.cost(), [], list(ds.days)
    for x in t.itertuples():
        for _ in range(20):
            d = names[rng.integers(len(names))]
            b = ds.days[d]
            i = int(np.searchsorted(b["min"], x.minute))
            if i < len(b["min"]) - 1:
                break
        o, h, l, c = _oriented(b, x.side)
        entry = o[i] + tick
        px, _, reason = _exit(o, h, l, c, i, entry, entry - x.risk, entry + x.reward * x.risk, tick, _fine(b, x.side))
        points = px - entry - fee
        rows.append({"day": d, "minute": x.minute, "side": x.side, "risk": x.risk, "reason": reason, "gross": points + fee,
                     "points": points, "r": points / x.risk, **_drift(c, i, entry, ds.step)})
    return pd.DataFrame(rows)


def count(symbol: str, timeframe: str) -> dict:
    """Signals and orders per week. No result is computed here."""
    ds, df = Dataset(symbol, timeframe), store.load(symbol, timeframe)
    f, weeks = shapes(df, ds.step), len(ds.days) / 5
    out = {"symbol": symbol, "timeframe": timeframe, "days": len(ds.days), "candle": float((df["high"] - df["low"]).mean())}
    for rule, kinds in TARGETS.items():
        for k in kinds:
            e = entries(ds, df, f[f["rule"] == rule], k)
            r = [x["entry"] - x["stop"] for x in e]
            out[f"{rule} · {k}"] = {"n": len(e), "week": round(len(e) / weeks, 1), "risk": float(np.median(r)) if r else None}
    return out


def study(symbol: str, timeframe: str, draws: int = DRAWS) -> dict:
    ds, df = Dataset(symbol, timeframe), store.load(symbol, timeframe)
    f, rng = shapes(df, ds.step), np.random.default_rng(SEED)
    rows, rand, splits, frames = {}, {}, {}, {}
    for rule, kinds in TARGETS.items():
        for kind in kinds:
            name, t = f"{rule} · {kind}", trades(ds, df, f[f["rule"] == rule], kind)
            totals = t.groupby("day")["points"].sum().sort_values(ascending=False)
            rows[name] = _row(t, ds) | daily(t, len(ds.days)) | {"total": float(totals.sum()), "without5": float(totals.iloc[5:].sum()), "reward": float(t["reward"].median())}
            frames[rule, kind] = t
            if rule == CONTROL:
                continue
            rand[name] = _summary([random_copy(ds, t, rng) for _ in range(draws)], rows[name])
            year = t["day"].map(lambda d: d.year)
            parts = {"compra": t["side"] > 0, "venda": t["side"] < 0}
            if year.nunique() > 1:
                parts |= {f"ano {y}": year == y for y in sorted(year.unique())}
            splits |= {f"{name}, {k}": _row(t[p], ds) for k, p in parts.items() if p.sum() > 1}
    return {"symbol": symbol, "timeframe": timeframe, "days_used": len(ds.days), "period": [str(min(ds.days)), str(max(ds.days))],
            "rows": rows, "random": rand, "splits": splits, "frames": frames}


def verdict(m1: dict, m5: dict, name: str) -> str:
    x = m1["rows"][name]
    if x["net"] <= 0:
        return "reprovado"
    ok = x["t_total"] >= 2 and m1["random"][name]["net"]["beaten"] >= 0.95 and m5["rows"][name]["net"] > 0
    return "aprovado" if ok else "inconclusivo"


def run() -> dict:
    from concurrent.futures import ProcessPoolExecutor
    with ProcessPoolExecutor(4) as pool:
        results = list(pool.map(study, *zip(*DATASETS)))
    out_dir = REPORTS_DIR / "estudos" / f"{datetime.now():%Y%m%d-%H%M%S}_setup_s9"
    out_dir.mkdir(parents=True, exist_ok=True)
    short = {TRAP: "armadilha", TEST: "teste", CONTROL: "controle"}
    for r in results:
        for (rule, kind), t in r.pop("frames").items():
            t.to_csv(out_dir / f"trades_{short[rule]}_{r['symbol'][:3]}_{r['timeframe']}_{kind.replace(':', 'x')}.csv", index=False)
    by = {(r["symbol"][:3], r["timeframe"]): r for r in results}
    names = [f"{rule} · {k}" for rule in (TRAP, TEST) for k in TARGETS[rule]]
    result = {"study": "setup_s9", "created": datetime.now().isoformat(timespec="seconds"),
              "verdict": {f"{a} · {n}": verdict(by[a, "M1"], by[a, "M5"], n) for a in ("WIN", "WDO") for n in names}, "results": results}
    (out_dir / "report.json").write_text(json.dumps(result, indent=2, ensure_ascii=False, default=str), encoding="utf-8")
    (out_dir / "report.md").write_text(_markdown(result), encoding="utf-8")
    result["report_dir"] = str(out_dir)
    return result


def _markdown(r: dict) -> str:
    lines = ["# Setup S9: PPI V com a regra do curso (mola / armadilha)", "",
             f"Gerado em {r['created']}. Holdout não usado. Regras, fontes e critério em `setup_s9.py`, fixados antes de rodar.", "",
             "| Ativo, entrada e alvo | Veredito |", "|---|---|", *[f"| {k} | {v} |" for k, v in r["verdict"].items()]]
    for x in r["results"]:
        lines += ["", f"## {x['symbol'][:3]} {x['timeframe']} · {x['period'][0]} → {x['period'][1]} ({x['days_used']} dias)", "",
                  *HEAD, *[_line(f"**{k}**", s) for k, s in x["rows"].items()], *[_line(k, s) for k, s in x["splits"].items()], "",
                  *[f"- {k}: Sharpe {s['sharpe']:.2f}, t {s['t_total']:+.1f}, total {s['total']:+.1f} pts, sem os 5 melhores dias {s['without5']:+.1f}, alvo mediano {s['reward']:.1f}x o risco. Saídas: "
                    + ", ".join(f"{a} {p:.0%}" for a, p in s["reasons"].items()) + "." for k, s in x["rows"].items()], "",
                  "| Hora sorteada | Operações | Risco mediano | Acerto | Líquido (pts) | Líquido (R) | 30 min sem stop |", "|---|---|---|---|---|---|---|",
                  *[_versus(k, s) for k, s in x["random"].items()]]
    return "\n".join(lines) + "\n"
