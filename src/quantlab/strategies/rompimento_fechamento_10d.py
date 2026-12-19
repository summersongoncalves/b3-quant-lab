"""Swing 10-day close breakout (daily bars) with a bracket and risk-based sizing.

A close above the highest of the previous 10 closes opens a long; a close below
the lowest opens a short. The side is held for `n_dias` bars (the engine enters
at the next open; the side is kept after a stop/target exit so it does not
re-enter). Early exit: long and close < min of previous 5 closes (short: mirror).
Stop = k * ATR(14), target = m * stop. Size = min(1, 2% * close / stop), fixed
at the trigger bar. Trading is blocked when the next business day falls on days
1-15 of Feb/May/Aug/Nov (earnings window). The first 30 bars never trade.
"""

import numpy as np
import pandas as pd

from quantlab.strategies import Strategy

WARMUP = 30
RISK = 0.02


def signals(df: pd.DataFrame, m: float, n_dias: int, k: float = 1.5) -> pd.DataFrame:
    close = df["close"]
    prev10 = pd.concat([close.shift(j) for j in range(1, 11)], axis=1)
    prev5 = prev10.iloc[:, :5]
    long_trig = (close > prev10.max(axis=1)).to_numpy()
    short_trig = (close < prev10.min(axis=1)).to_numpy()
    long_exit = (close < prev5.min(axis=1)).to_numpy()
    short_exit = (close > prev5.max(axis=1)).to_numpy()

    prev_close = close.shift(1)
    tr = pd.concat([df["high"] - df["low"], (df["high"] - prev_close).abs(), (df["low"] - prev_close).abs()], axis=1).max(axis=1)
    atr = tr.ewm(alpha=1 / 14, adjust=False).mean()
    stop = k * atr
    frac_all = np.minimum(1.0, RISK * close / stop).to_numpy()

    # Calendar business day after t (does not look at the future index).
    nxt = df.index + pd.offsets.BDay(1)
    blocked = np.asarray(nxt.month.isin([2, 5, 8, 11]) & (nxt.day <= 15))

    n = len(df)
    pos = np.zeros(n)
    left, held, prev_pos = 0, 0.0, 0.0
    for i in range(n):
        cur = 0.0
        if blocked[i]:
            left = 0
        elif left > 0:
            side = np.sign(held)
            if (side > 0 and long_exit[i]) or (side < 0 and short_exit[i]):
                left = 0
            else:
                cur, left = held, left - 1
        elif i >= WARMUP and prev_pos == 0.0 and np.isfinite(frac_all[i]) and (long_trig[i] or short_trig[i]):
            held = (1.0 if long_trig[i] else -1.0) * frac_all[i]
            cur, left = held, n_dias - 1
        pos[i] = cur
        prev_pos = cur

    return pd.DataFrame({"position": pos, "stop": stop, "target": m * stop}, index=df.index)


STRATEGY = Strategy(
    name="rompimento_fechamento_10d",
    description="Swing: close breakout of 10 closes, stop 1.5 ATR, target m*stop, risk-sized position, 5-close channel exit, time exit",
    timeframe="D1",
    daytrade=False,
    signal_fn=signals,
    params={"m": 1.5, "n_dias": 7},
    grid={"m": [1.5, 2.0], "n_dias": [5, 7]},
    title="Rompimento do fechamento de 10 pregões",
    summary="Compra quando fecha acima do maior fechamento dos 10 pregões anteriores (vende no espelho), com stop de 1,5 ATR, alvo maior que o stop, posição que arrisca 2% do capital e saída em poucos pregões ou se o rompimento falhar.",
    param_help={
        "m": "Tamanho do alvo em múltiplos do stop (1,5 = alvo 50% maior que o stop).",
        "n_dias": "Quantos pregões a posição fica no máximo aberta antes de sair por tempo.",
    },
)
