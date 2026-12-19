"""Swing false breakout of the 10-day extreme (Turtle Soup and Turtle Soup +1), daily bars.

Long trigger at close t: low(t) < min(low[t-10..t-1]) and close(t) back above it
(same day), or close(t-1) was below the previous day's 10-day low and close(t) is
back above it (+1). Short is the mirror with highs. Extreme `ext` = min(low t, low t-1)
(short: max of highs). Stop = max(distance to ext + 0.25 ATR, k * ATR), target = m * stop,
size = min(1, 2% * close / stop), all fixed at the trigger bar. The side is held for
`n_dias` bars (kept after a stop/target exit so the engine does not re-enter) and
closed early on the first close beyond `ext`. Trading is blocked when the next
business day falls on days 1-15 of Feb/May/Aug/Nov. The first 30 bars never trade.
"""

import numpy as np
import pandas as pd

from quantlab.strategies import Strategy

WARMUP = 30
RISK = 0.02
BUFFER = 0.25
LOOKBACK = 10


def signals(df: pd.DataFrame, m: float, n_dias: int, k: float = 1.25) -> pd.DataFrame:
    high, low, close = df["high"], df["low"], df["close"]
    prev_close = close.shift(1)
    tr = pd.concat([high - low, (high - prev_close).abs(), (low - prev_close).abs()], axis=1).max(axis=1)
    atr = tr.ewm(alpha=1 / 14, adjust=False).mean()

    min_d = low.shift(1).rolling(LOOKBACK).min()
    max_d = high.shift(1).rolling(LOOKBACK).max()
    long_trig = ((low < min_d) & (close > min_d)) | ((prev_close < min_d.shift(1)) & (close > min_d.shift(1)))
    short_trig = ((high > max_d) & (close < max_d)) | ((prev_close > max_d.shift(1)) & (close < max_d.shift(1)))
    long_trig = long_trig.to_numpy() & ~short_trig.to_numpy()
    short_trig = short_trig.to_numpy() & ~long_trig
    ext_long = np.minimum(low, low.shift(1)).to_numpy()
    ext_short = np.maximum(high, high.shift(1)).to_numpy()

    # Calendar business day after t (does not look at the future index).
    nxt = df.index + pd.offsets.BDay(1)
    blocked = np.asarray(nxt.month.isin([2, 5, 8, 11]) & (nxt.day <= 15))

    c, a = close.to_numpy(), atr.to_numpy()
    n = len(df)
    pos = np.zeros(n)
    stop_out = np.full(n, np.nan)
    tgt_out = np.full(n, np.nan)
    left, held, ext, h_stop, prev_pos = 0, 0.0, np.nan, np.nan, 0.0
    for i in range(n):
        cur = 0.0
        if blocked[i]:
            left = 0
        elif left > 0:
            if (held > 0 and c[i] < ext) or (held < 0 and c[i] > ext):
                left = 0
            else:
                cur, left = held, left - 1
        elif i >= WARMUP and prev_pos == 0.0 and np.isfinite(a[i]) and (long_trig[i] or short_trig[i]):
            side = 1.0 if long_trig[i] else -1.0
            ext = ext_long[i] if side > 0 else ext_short[i]
            struct = side * (c[i] - ext) + BUFFER * a[i]
            h_stop = max(struct, k * a[i])
            held = side * min(1.0, RISK * c[i] / h_stop)
            cur, left = held, n_dias - 1
        pos[i] = cur
        if cur != 0.0:
            stop_out[i], tgt_out[i] = h_stop, m * h_stop
        prev_pos = cur

    return pd.DataFrame({"position": pos, "stop": stop_out, "target": tgt_out}, index=df.index)


STRATEGY = Strategy(
    name="falso_rompimento_diario_10d",
    description="Swing: false breakout of the 10-day extreme (Turtle Soup / +1), stop behind the wick with ATR floor, target m*stop, risk-sized, structure and time exits",
    timeframe="D1",
    daytrade=False,
    signal_fn=signals,
    params={"m": 1.0, "n_dias": 7},
    grid={"m": [1.0, 1.5], "n_dias": [5, 7]},
    title="Falso rompimento da faixa de 10 pregões",
    summary="Compra quando o preço fura a mínima dos 10 pregões anteriores e o fechamento volta para dentro (no mesmo dia ou no seguinte), vende no espelho, com stop atrás do pavio, alvo dentro da faixa, posição que arrisca 2% do capital e saída se fechar além do pavio ou em poucos pregões.",
    param_help={
        "m": "Tamanho do alvo em múltiplos do stop (1,0 = alvo igual ao stop).",
        "n_dias": "Quantos pregões a posição fica no máximo aberta antes de sair por tempo.",
    },
)
