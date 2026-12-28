"""Detector of the "Padrão V" (e-book "Padrão V - Herói ou Vilão", sent by the user's friend).

DETECTION ONLY. Nothing here computes profit, hit rate or what price did after the
signal, and the example charts stop at the signal candle. The shape must be approved
by the friend first; stop, targets and the backtest come later.

Shape for a buy (a sell is the mirror). Points are drawn the way one draws legs by hand:
  L0  previous bottom
  H0  top between the two bottoms
  L1  tip of the V: a bottom below L0 (the previous bottom was lost)
  H1  top of the second leg: a candle must close back above L0
  L2  retest: the pullback from H1, at least MIN_PULL and at most MAX_PULL of L1-H1
  signal  a candle closes TURN x leg above L2. A real entry would be the next open.

The book gives the shape, the lost bottom and the 90% limit. These are ours:
  leg = LEG_X times the average candle range of about one session. A leg only turns
      when a candle CLOSES that far from the extreme, so a turn is known late, as in
      real life. Nothing uses a later candle.
  MIN_PULL, TURN, and MAX_LEG2: if the second leg grows beyond MAX_LEG2 times the
      first one, price left without a retest and the V is dropped.
There is no time limit, and legs may start on the previous day. The drawing restarts
on days with an unusual opening gap (contract roll), where old prices do not compare.
"""

import json
from datetime import datetime

import numpy as np
import pandas as pd

from quantlab.config import REPORTS_DIR
from quantlab.data import store
from quantlab.research.setup_s1 import GAP_QUANTILE, allowed_days
from quantlab.research.setup_s3 import volume_pct

LEG_X = 6
MIN_PULL = 1 / 3
MAX_PULL = 0.9
MAX_LEG2 = 2.0
TURN = 0.5
SESSION = 540
SEED = 21


def leg_size(high: np.ndarray, low: np.ndarray, leg_x: float = LEG_X, session: int = SESSION) -> np.ndarray:
    return pd.Series(high - low).rolling(session, min_periods=session // 9).mean().to_numpy() * leg_x


def _find(h, l, c, leg, restart) -> list[dict]:
    """Buy-side shapes on oriented arrays. Each point is a candle index."""
    out, restart = [], set(restart)
    pivots, way, hi, lo, v = [], 0, 0, 0, None

    def close_v(status, i):
        nonlocal v
        if v["ok"]:  # before the lost bottom is recovered there is no V to report
            out.append({"L0": v["L0"], "H0": v["H0"], "L1": v["L1"], "H1": v["H1"], "L2": v["L2"], "end": i, "status": status})
        v = None

    for i in range(len(c)):
        if i in restart:
            pivots, way, hi, lo, v = [], 0, i, i, None
        if np.isnan(leg[i]):
            hi = lo = i
            continue

        if v:
            bottom = l[v["L1"]]
            if l[i] < bottom:
                close_v("perdeu a ponta do V", i)
            else:
                if h[i] > h[v["H1"]]:
                    v["H1"], v["L2"] = i, None
                elif v["L2"] is None or l[i] < l[v["L2"]]:
                    v["L2"] = i
                up = h[v["H1"]] - bottom
                pull = (h[v["H1"]] - l[v["L2"]]) / up if v["L2"] is not None else 0.0
                v["ok"] = v["ok"] or c[i] > l[v["L0"]]
                if pull > MAX_PULL:
                    close_v("devolveu mais de 90%", i)
                elif up > MAX_LEG2 * (h[v["H0"]] - bottom):
                    close_v("foi embora sem reteste", i)
                elif v["ok"] and pull >= MIN_PULL and i > v["L2"] and c[i] >= l[v["L2"]] + TURN * leg[i]:
                    close_v("sinal", i)

        # legs: way +1 is rising (looking for a top), -1 falling, 0 not known yet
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
                v = {"L0": pivots[-3][1], "H0": pivots[-2][1], "L1": lo, "H1": hi, "ok": c[i] > l[pivots[-3][1]],
                     "L2": hi + 1 + int(np.argmin(l[hi + 1:i + 1])) if hi < i else None}
    return out


def detect(df: pd.DataFrame, leg_x: float = LEG_X, restart=(), session: int = SESSION) -> pd.DataFrame:
    """One row per V, buys (side 1) and sells (side -1), in time order. `session` is in candles."""
    h, l, c = (df[k].to_numpy(float) for k in ("high", "low", "close"))
    leg = leg_size(h, l, leg_x, session)
    rows = [{"side": s, **v} for s, (a, b, x) in ((1, (h, l, c)), (-1, (-l, -h, -c))) for v in _find(a, b, x, leg, restart)]
    cols = ["side", "L0", "H0", "L1", "H1", "L2", "end", "status"]
    return pd.DataFrame(rows, columns=cols).sort_values("end", ignore_index=True)


def jump_starts(df: pd.DataFrame) -> list[int]:
    """First candle of each day with an unusual opening gap (same cut as S1)."""
    day = pd.Series(np.arange(len(df)), index=df.index).groupby(df.index.normalize()).first()
    pos = day.to_numpy()
    gap = np.abs(df["open"].to_numpy(float)[pos[1:]] - df["close"].to_numpy(float)[pos[1:] - 1])
    return [int(p) for p, g in zip(pos[1:], gap) if g > np.quantile(gap, GAP_QUANTILE)]


COLORS = [(350, "#ff3030"), (250, "#ff9a1f"), (150, "#ffe600"), (50, "#e8e8e8"), (0, "#4a7dff")]


def draw(ax, df: pd.DataFrame, pct: np.ndarray, v, title: str) -> None:
    """Candles up to the signal and nothing after it, so nobody judges by the outcome."""
    first = max(0, min(v.L0, v.H0) - 25)
    o, h, l, c = (df[k].to_numpy(float) for k in ("open", "high", "low", "close"))
    ax.set_facecolor("black")
    for i in range(first, v.end + 1):
        col = next((x for lim, x in COLORS if pct[i] >= lim), "#e8e8e8")
        ax.plot([i, i], [l[i], h[i]], color=col, lw=0.7)
        ax.bar(i, max(abs(c[i] - o[i]), 5), bottom=min(o[i], c[i]), width=0.7, color="black" if c[i] > o[i] else col, edgecolor=col, lw=0.7)
    lows, highs = (l, h) if v.side > 0 else (h, l)
    pts = [(v.H0, highs[v.H0]), (v.L1, lows[v.L1]), (v.H1, highs[v.H1])]
    ax.plot(*zip(*pts), color="#c04dff", lw=2.4)
    ax.plot([v.L0, v.H1], [lows[v.L0]] * 2, color="#39c5ff", lw=1, ls="--")
    ax.plot(*zip(pts[-1], (v.L2, lows[v.L2])), color="#c04dff", lw=1.3, ls=":")
    down = v.side > 0
    for i, y, txt, below in ((v.L0, lows[v.L0], "anterior", down), (v.L1, lows[v.L1], "ponta", down), (v.L2, lows[v.L2], "reteste", down)):
        ax.annotate(txt, (i, y), (0, -13 if below else 6), textcoords="offset points", ha="center", color="#39c5ff", fontsize=8)
    ax.axvline(v.end, color="#3ddc84", lw=1)
    days = df.index[first:v.end + 1].normalize()
    for k in np.nonzero(days[1:] != days[:-1])[0]:
        ax.axvline(first + k + 0.5, color="#666666", lw=0.8, ls=":")
    ticks = np.linspace(first, v.end, 6).astype(int)
    ax.set_xticks(ticks, [f"{df.index[t]:%d/%m %H:%M}" for t in ticks], fontsize=7)
    ax.tick_params(axis="y", labelsize=7)
    ax.set_xlim(first - 1, v.end + max(3, (v.end - first) * 0.04))
    ax.margins(y=0.1)
    ax.set_title(title, fontsize=10, loc="left")


def run(symbol: str = "WIN$N", timeframe: str = "M1", examples: int = 12) -> dict:
    """Count the shapes and draw randomly picked signals, half buys and half sells."""
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt

    df = store.load(symbol, timeframe)
    keep, audit = allowed_days(df)
    restart = jump_starts(df)
    day = df.index.normalize()
    counts = {}
    for x in (4, 6, 8, 10):
        f = detect(df, x, restart)
        f = f[day[f["end"]].isin(keep)]
        s = f[f["status"] == "sinal"]
        counts[x] = {"formas": len(f), "sinais": len(s), "sinais_por_dia": round(len(s) / len(keep), 2),
                     "compras": int((s["side"] > 0).sum()), "dois_dias": int((day[s["L0"]] != day[s["end"]]).sum()),
                     "duracao_mediana_min": float((s["end"] - s["L0"]).median()) if len(s) else None,
                     "status": f["status"].value_counts().to_dict()}
        if x == LEG_X:
            found = s.astype({"L2": int})
    rng = np.random.default_rng(SEED)
    picked = []
    for side in (1, -1):
        g = found[found["side"] == side]
        g = g.iloc[rng.permutation(len(g))]
        g = g[~pd.Series(day[g["end"]], index=g.index).duplicated()]
        picked.append(g.head(examples // 2))
    picked = pd.concat(picked).sort_values("end", ignore_index=True)

    out = REPORTS_DIR / "estudos" / f"{datetime.now():%Y%m%d-%H%M%S}_padrao_v"
    out.mkdir(parents=True, exist_ok=True)
    pct = volume_pct(df["volume"].astype(float)).to_numpy()
    files, listing = [], []
    for p in range(0, len(picked), 4):
        fig, axes = plt.subplots(2, 2, figsize=(17, 10), layout="constrained")
        for ax in axes.flat[len(picked) - p:]:
            ax.axis("off")
        for ax, (k, v) in zip(axes.flat, picked.iloc[p:p + 4].iterrows()):
            when = df.index[v.end]
            name = "V (compra)" if v.side > 0 else "V invertido (venda)"
            draw(ax, df, pct, v, f"{k + 1}. {name} · {when:%d/%m/%Y} · sinal às {when:%H:%M}")
            listing.append({"n": k + 1, "lado": name, **{q: str(df.index[v[q]]) for q in ("L0", "H0", "L1", "H1", "L2", "end")}})
        files.append(out / f"exemplos_{p // 4 + 1}.png")
        fig.savefig(files[-1], dpi=105)
        plt.close(fig)
    result = {"study": "padrao_v_detector", "created": datetime.now().isoformat(timespec="seconds"), "symbol": symbol, "timeframe": timeframe,
              "period": [str(day.min().date()), str(day.max().date())], "audit": audit, "restarts": len(restart),
              "leg_x": LEG_X, "counts": counts, "examples": listing}
    (out / "deteccao.json").write_text(json.dumps(result, indent=2, ensure_ascii=False, default=str), encoding="utf-8")
    return {**result, "report_dir": str(out), "files": [str(f) for f in files]}
