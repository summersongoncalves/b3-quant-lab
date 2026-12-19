"""Swing pullback in the direction of the 50-day trend (daily bars) with a bracket.

Trend = slope of the 50-day SMA over 20 bars. In an uptrend, a close below the
previous three closes opens a long; in a downtrend, a close above the previous
three closes opens a short. The side is held for `n_dias` bars (the engine
enters at the next open and leaves at the end of the window, or earlier on
stop/target; the side is kept after a bracket exit so the engine does not
re-enter). Stop = min(1 ATR(14), 2% of close); target = m * stop. Trading is
blocked when the next business day falls on days 1-15 of Feb/May/Aug/Nov
(earnings window). The first 70 bars never trade (warm-up).
"""

import numpy as np
import pandas as pd

from quantlab.strategies import Strategy

WARMUP = 70


def signals(df: pd.DataFrame, m: float, n_dias: int) -> pd.DataFrame:
    close = df["close"]
    sma = close.rolling(50).mean()
    trend = np.sign(sma - sma.shift(20)).fillna(0.0)

    prev = pd.concat([close.shift(k) for k in (1, 2, 3)], axis=1)
    long_trig = (trend > 0) & (close < prev.min(axis=1))
    short_trig = (trend < 0) & (close > prev.max(axis=1))
    side_trig = np.where(long_trig, 1.0, np.where(short_trig, -1.0, 0.0))

    prev_close = close.shift(1)
    tr = pd.concat([df["high"] - df["low"], (df["high"] - prev_close).abs(), (df["low"] - prev_close).abs()], axis=1).max(axis=1)
    atr = tr.ewm(alpha=1 / 14, adjust=False).mean()

    # Calendar business day after t (does not look at the future index).
    nxt = df.index + pd.offsets.BDay(1)
    blocked = np.asarray(nxt.month.isin([2, 5, 8, 11]) & (nxt.day <= 15))

    n = len(df)
    pos = np.zeros(n)
    left, side, prev_pos = 0, 0.0, 0.0
    for i in range(n):
        if blocked[i]:
            left, cur = 0, 0.0
        elif left > 0:
            cur, left = side, left - 1
        elif i >= WARMUP and prev_pos == 0.0 and side_trig[i] != 0.0:
            side = side_trig[i]
            cur, left = side, n_dias - 1
        else:
            cur = 0.0
        pos[i] = cur
        prev_pos = cur

    stop = np.minimum(atr, 0.02 * close)
    return pd.DataFrame({"position": pos, "stop": stop, "target": m * stop}, index=df.index)


STRATEGY = Strategy(
    name="recuo_tendencia_50d",
    description="Swing: pullback of 3 closes in the direction of the 50-day SMA slope, bracket ~1 ATR, time exit",
    timeframe="D1",
    daytrade=False,
    signal_fn=signals,
    params={"m": 1.5, "n_dias": 7},
    grid={"m": [1.5, 2.0, 2.5], "n_dias": [5, 7]},
    title="Recuo a favor da tendência de 50 dias",
    summary="Compra quando fecha abaixo dos 3 fechamentos anteriores com a média de 50 dias subindo (e vende no espelho), com stop de até 2%, alvo maior que o stop e saída em poucos pregões.",
    param_help={
        "m": "Tamanho do alvo em múltiplos do stop (1,5 = alvo 50% maior que o stop).",
        "n_dias": "Quantos pregões a posição fica no máximo aberta antes de sair por tempo.",
    },
)
