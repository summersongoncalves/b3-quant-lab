"""One-shot holdout check of 007 (direcao_do_dia, WIN M5). Verdict rule: see the hypothesis file."""

import json
from datetime import datetime

import numpy as np
import pandas as pd

from quantlab.backtest import engine
from quantlab.backtest.instruments import WIN
from quantlab.backtest.metrics import summarize
from quantlab.config import REPORTS_DIR, RESEARCH_DIR
from quantlab.data import store
from quantlab.strategies import load

LAST_DAY = pd.Timestamp("2026-12-16")  # 2026-12-17 was downloaded only until 12:30
RESEARCH_AVG = 16.78
DRAWS = 1000


def daily_t(pnl, dates, days):
    d = pnl.groupby(dates.dt.normalize()).sum().reindex(days, fill_value=0.0)
    return float(d.mean() / d.std() * np.sqrt(len(d)))


def main():
    log = RESEARCH_DIR / "holdout_log.jsonl"
    if log.exists() and any(json.loads(x)["strategy"] == "direcao_do_dia" for x in log.read_text(encoding="utf-8").splitlines()):
        raise RuntimeError("007 already used the holdout.")
    s = load("direcao_do_dia")
    df = store.load("WIN$N", "M5", include_holdout=True)
    df = df[df.index.normalize() <= LAST_DAY]
    cut = store.holdout_start("WIN$N", "M5")
    target = s.signals(df)[df.index >= cut]
    h = df.loc[target.index]
    days = h.index.normalize().unique()

    res = engine.run(h, target, WIN, True)
    t, pnl = res.trades, res.trades["pnl"]
    summary = summarize(res)
    no5 = pnl.sort_values().iloc[:-5].sum()
    if pnl.sum() <= 0:
        verdict = "REPROVADA"
    elif pnl.mean() >= RESEARCH_AVG / 2 and no5 > 0:
        verdict = "PASSA PARA SIMULAÇÃO"
    else:
        verdict = "INCONCLUSIVA"

    # Random side: each trade keeps day, time and distances; precompute both sides.
    flipped = target.copy()
    flipped["position"] = -flipped["position"]
    flip = engine.run(h, flipped, WIN, True).trades["pnl"]
    assert len(flip) == len(pnl)
    rng = np.random.default_rng(7)
    pick = rng.random((DRAWS, len(pnl))) < 0.5
    rand = np.where(pick, pnl.to_numpy(), flip.to_numpy()).sum(axis=1)

    # Chance of a non-positive total in a sample this size if the research edge were real.
    rdf = store.load("WIN$N", "M5")
    rt = engine.run(rdf, s.signals(rdf), WIN, True).trades["pnl"].to_numpy()
    boot = rng.choice(rt, (10000, len(pnl))).sum(axis=1)

    naked = engine.run(h, target["position"], WIN, True).trades["pnl"]
    info = {
        "no5best": no5, "t_daily": daily_t(pnl, t["entry"], days),
        "beats_random_side_pct": float((rand < pnl.sum()).mean() * 100), "random_side_mean_total": float(rand.mean()),
        "flipped_total": float(flip.sum()),
        "cost2x_total": float(engine.run(h, target, WIN, True, cost_mult=2).trades["pnl"].sum()),
        "no_bracket_total": float(naked.sum()),
        "research_avg_all": float(rt.mean()), "boot_p_nonpositive": float((boot <= 0).mean()),
        "boot_p_this_or_worse": float((boot <= pnl.sum()).mean()),
        "max_drawdown_brl": float((pnl.cumsum() - pnl.cumsum().cummax().clip(lower=0)).min()),
        "max_losing_streak": int((pnl <= 0).groupby((pnl > 0).cumsum()).sum().max()),
        "exits": t.groupby("exit_reason")["pnl"].agg(["size", "sum"]).round(2).to_dict("index"),
        "side": {str(k): v for k, v in t.groupby("side")["pnl"].agg(["size", "sum", "mean"]).round(2).to_dict("index").items()},
        "month": pnl.groupby(t["entry"].dt.strftime("%Y-%m")).agg(["size", "sum"]).round(2).to_dict("index"),
    }
    ts = datetime.now()
    out = REPORTS_DIR / f"{ts:%Y%m%d-%H%M%S}_holdout_direcao_do_dia_WIN_N_M5"
    out.mkdir(parents=True)
    entry = {"ts": ts.isoformat(timespec="seconds"), "strategy": s.name, "dataset": "WIN_N_M5", "params": {},
             "verdict": verdict, "summary": summary, "info": info}
    with log.open("a", encoding="utf-8") as f:
        f.write(json.dumps(entry, default=str, ensure_ascii=False) + "\n")
    (out / "report.json").write_text(json.dumps(entry, indent=2, default=str, ensure_ascii=False), encoding="utf-8")
    t.to_csv(out / "trades.csv", index=False)
    print(json.dumps(entry, indent=1, default=str, ensure_ascii=False), out)


if __name__ == "__main__":
    main()
