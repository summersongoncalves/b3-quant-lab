import numpy as np
import pandas as pd

from quantlab.research.volume_study import relative_volume, roll_days


def _days(n_days, start="2026-05-01", bars=("09:15", "09:20", "13:00")):
    rows = []
    for d in pd.bdate_range(start, periods=n_days):
        for i, b in enumerate(bars):
            rows.append((pd.Timestamp(f"{d.date()} {b}"), 1000 * (3 - i)))  # U-shape-ish: earlier = bigger
    idx, vol = zip(*rows)
    px = np.full(len(idx), 100.0)
    return pd.DataFrame({"open": px, "high": px + 1, "low": px - 1, "close": px, "volume": vol}, index=pd.DatetimeIndex(idx))


def test_relative_volume_compares_with_the_same_clock_time():
    df = _days(22)
    last_13h = df.index[-1]
    df.loc[last_13h, "volume"] = 3000  # 3x the usual 13:00 volume, but equal to a normal 09:15
    rv = relative_volume(df)
    assert np.isnan(rv.iloc[0])  # no history yet
    assert rv.loc[last_13h] == 3.0
    assert rv.iloc[-3] == 1.0  # the last 09:15 is normal


def test_win_roll_is_the_biggest_gap_mid_even_month():
    df = _days(45, start="2026-05-25")
    day = df.index.normalize()
    roll = pd.Timestamp("2026-06-17")
    early = pd.Timestamp("2026-06-03")
    df.loc[day >= early, ["open", "high", "low", "close"]] += 300   # gap outside the window
    df.loc[day >= roll, ["open", "high", "low", "close"]] += 1500   # the roll gap
    rolls = roll_days(df, "WIN$N")
    assert roll in rolls and early not in rolls
