"""Confirmed retest of a marked bottom (user setup S2, v2), long only.

A bottom is marked at bar j when its low is strictly below the lows of the 2
bars on each side; it only exists at the close of bar j+2. The level L is that
low, the stop distance sd is 0.3% of L (rounded up to cents). A level is armed
once the pullback peak reaches L + 2*sd and dies if a bar trades at L - sd or
lower. After a touch (low <= L + 0.01) the level must be armed again, with the
peak restarted.

Signal at bar i (same session, i <= last bar - 2): the bar touched an armed
level without reaching the stop, closed back above L, (optionally) traded less
volume than the bar that made the bottom, the target is at least 0.40% of the
close, and no position is open. Entry is the next open (engine). Stop is at
L - sd and target is frac_alvo * (peak - close). Distances are measured from
the signal close; the engine applies them from the entry open.

The position is held until the stop or target is hit (tracked here with the
same levels the engine uses, from the entry open) or the session ends.
"""

import numpy as np
import pandas as pd

from quantlab.strategies import Strategy

TICK = 0.01
STOP_PCT = 0.003
ARM_MULT = 2.0
SWING = 2
MIN_TARGET_PCT = 0.004


def _cents_up(x: float) -> float:
    return float(np.ceil(round(x / TICK, 6)) * TICK)


def _day(o, h, l, c, v, frac_alvo: float, filtro_volume: bool):
    n = len(o)
    pos = np.zeros(n)
    stop_d = np.full(n, np.nan)
    take_d = np.full(n, np.nan)
    levels: list[dict] = []
    open_i = -1  # signal bar of the open trade
    sl = tp = np.nan
    for i in range(n):
        j = i - SWING - 1  # bottom confirmed at the close of bar i-1
        if j >= SWING and l[j] < min(l[j - 2], l[j - 1], l[j + 1], l[j + 2]):
            levels.append({"L": l[j], "sd": _cents_up(l[j] * STOP_PCT), "peak": h[j + 1:i].max(), "vol": v[j]})

        exited = False
        if open_i >= 0:
            if i == open_i + 1:  # fill known at the close of the entry bar
                sl, tp = o[i] - stop_d[open_i], o[i] + take_d[open_i]
            if i >= open_i + 1 and (l[i] <= sl or h[i] >= tp):
                open_i, exited = -1, True
            else:
                pos[i] = 1.0

        if open_i < 0 and not exited and i <= n - 3:
            cands = [lv for lv in levels
                     if lv["peak"] >= lv["L"] + ARM_MULT * lv["sd"]
                     and lv["L"] - lv["sd"] < l[i] <= lv["L"] + TICK]
            if cands:
                lv = max(cands, key=lambda x: x["L"])
                target = frac_alvo * (lv["peak"] - c[i])
                if (c[i] > lv["L"] and (not filtro_volume or v[i] < lv["vol"])
                        and target >= MIN_TARGET_PCT * c[i]):
                    pos[i] = 1.0
                    stop_d[i] = c[i] - (lv["L"] - lv["sd"])
                    take_d[i] = target
                    open_i = i

        for lv in levels:  # levels learn from this bar
            if l[i] <= lv["L"] - lv["sd"]:
                lv["dead"] = True
            elif l[i] <= lv["L"] + TICK:
                lv["peak"] = -np.inf
            else:
                lv["peak"] = max(lv["peak"], h[i])
        levels = [lv for lv in levels if not lv.get("dead")]
    return pos, stop_d, take_d


def signals(df: pd.DataFrame, frac_alvo: float = 1.0, filtro_volume: bool = True) -> pd.DataFrame:
    position = np.zeros(len(df))
    stop = np.full(len(df), np.nan)
    target = np.full(len(df), np.nan)
    arrays = {k: df[k].to_numpy(dtype=float) for k in ("open", "high", "low", "close", "volume")}
    day = df.index.normalize()
    for _, idx in pd.Series(np.arange(len(df))).groupby(day):
        ix = idx.to_numpy()
        p, s, t = _day(arrays["open"][ix], arrays["high"][ix], arrays["low"][ix],
                       arrays["close"][ix], arrays["volume"][ix], frac_alvo, filtro_volume)
        position[ix], stop[ix], target[ix] = p, s, t
    return pd.DataFrame({"position": position, "stop": stop, "target": target}, index=df.index)


STRATEGY = Strategy(
    name="reteste_fundo_confirmado",
    description="Long on a confirmed retest of a marked bottom (candle closes back above, lower volume), stop 0.3% below the bottom, target before the pullback peak",
    timeframe="M5",
    daytrade=True,
    signal_fn=signals,
    params={"frac_alvo": 1.0, "filtro_volume": True},
    grid={"frac_alvo": [0.75, 1.0], "filtro_volume": [False, True]},
    title="Reteste do fundo confirmado",
    summary="Compra quando o preço volta ao fundo marcado, fecha acima dele com volume menor que o do fundo, com stop 0,3% abaixo do fundo e alvo antes do topo do recuo.",
    param_help={
        "frac_alvo": "Fração do caminho até o topo do recuo usada como alvo (1,0 = até o topo, 0,75 = realiza antes).",
        "filtro_volume": "Se ligado, exige que o candle do reteste tenha menos volume que o candle que fez o fundo.",
    },
)
