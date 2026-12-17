import numpy as np
import pandas as pd

from quantlab.research.setup_s1 import simulate


def _day(closes, start="2026-03-02 09:00", volume=100):
    """1-minute bars from a close path: open = previous close, high/low = +-5 around the body."""
    idx = pd.date_range(start, periods=len(closes), freq="1min")
    c = np.array(closes, float)
    o = np.r_[c[0], c[:-1]]
    return pd.DataFrame({"open": o, "high": np.maximum(o, c) + 5, "low": np.minimum(o, c) - 5,
                         "close": c, "volume": volume}, index=idx)


def _uptrend_then_pullback(after):
    # Rally from 100.000 (3+ candles above everything), then ONE sharp candle down
    # through the VWAP (the EMAs were still rising at the candle before), then `after`.
    rally = list(range(100_000, 100_400, 20))
    return _day(rally + [100_150] + after)


def test_long_fills_at_vwap_and_hits_target():
    df = _uptrend_then_pullback(list(range(100_160, 100_600, 30)))
    trades = simulate(df, "WIN$N", 1)
    assert len(trades) >= 1
    first = trades.iloc[0]
    assert first["side"] == 1 and first["reason"] == "alvo"
    assert first["points"] == 150
    assert np.isclose(first["brl"], 150 * 0.20 - 2 * 0.25)


def test_stop_and_target_in_the_same_minute_counts_as_stop():
    df = _uptrend_then_pullback([100_160] * 3)
    trades = simulate(df, "WIN$N", 1)
    entry_px = trades.iloc[0]["entry_px"]
    # One wild minute after the fill touches both target and stop.
    t = trades.iloc[0]["entry_time"] + pd.Timedelta(minutes=1)
    df.loc[t, ["high", "low"]] = [entry_px + 200, entry_px - 200]
    first = simulate(df, "WIN$N", 1).iloc[0]
    assert first["reason"] == "stop (alvo no mesmo candle)"
    assert first["points"] == -155  # stop 150 + 1 tick of slippage


def test_no_trade_without_a_trend():
    flat = _day([100_000 + (10 if i % 2 else -10) for i in range(120)])
    assert simulate(flat, "WIN$N", 1).empty
