import numpy as np
import pandas as pd

from quantlab.research.setup_s7 import context, day_trades, fill


def _bars(rows, n=40):
    a = np.array(rows + [rows[-1]] * (n - len(rows)), float)
    return {k: a[:, j].copy() for j, k in enumerate(("open", "high", "low", "close"))} | {"min": 540 + 5 * np.arange(n)}


MOTHER, INSIDE = (100, 120, 80, 90), (95, 110, 90, 100)


def _run(rows, side=1, **kw):
    b = _bars(rows)
    sig = {1: np.zeros(40, bool), -1: np.zeros(40, bool)}
    sig[side][1] = True
    return day_trades(b, sig, 1, 5, **kw)


def test_buys_above_the_inside_bar_with_stop_below_and_target_twice_the_risk():
    t = _run([MOTHER, INSIDE, (100, 109, 95, 108), (108, 115, 105, 114), (114, 170, 113, 165)])
    assert len(t) == 1
    t = t[0]
    assert (t["bar"], t["entry"], t["stop"], t["target"]) == (3, 112, 89, 158)      # trigger 111 plus 1 tick
    assert (t["exit"], t["reason"]) == (158, "alvo")


def test_order_dies_when_the_low_breaks_first():
    assert _run([MOTHER, INSIDE, (100, 105, 85, 88), (88, 200, 88, 190)]) == []


def test_ambiguous_entry_candle_is_a_loss_unless_optimistic():
    rows = [MOTHER, INSIDE, (95, 120, 85, 118), (118, 200, 117, 190)]
    assert _run(rows)[0]["reason"] == "stop"
    assert _run(rows, optimistic=True)[0]["reason"] == "alvo"
    closed_below = [MOTHER, INSIDE, (95, 120, 80, 85), (85, 200, 84, 190)]
    assert _run(closed_below, optimistic=True)[0]["reason"] == "stop"


def test_mirror_sell():
    t = _run([(100, 120, 80, 110), (105, 110, 90, 100), (100, 101, 85, 86), (86, 87, 20, 25)], side=-1)[0]
    assert (t["side"], -t["entry"], -t["stop"], t["reason"]) == (-1, 88, 111, "alvo")


def test_per_second_fill_respects_the_order_of_prices():
    b = _bars([MOTHER, INSIDE, (95, 120, 85, 118)])
    o, h, l = b["open"], b["high"], b["low"]
    low_first = (np.array([2, 2, 2]), np.array([95.0, 85, 115]))
    high_first = (np.array([2, 2, 2]), np.array([95.0, 111, 85]))
    assert fill(o, h, l, 1, 30, 1, low_first) is None
    assert fill(o, h, l, 1, 30, 1, high_first)[:2] == (2, 112)


def test_context_uses_no_future_candle():
    rng = np.random.default_rng(3)
    c = 1000 + rng.normal(0, 5, 20000).cumsum()
    w = rng.uniform(1, 9, (2, 20000))
    df = pd.DataFrame({"high": c + w[0], "low": c - w[1], "close": c}, index=pd.date_range("2025-01-06 09:00", periods=20000, freq="min"))
    full = context(df)
    assert full["sem zigue-zague buy"].any() and full["principal buy"].any() and full["principal sell"].any()
    for cut in (3000, 6111, 19990):
        pd.testing.assert_frame_equal(context(df.iloc[:cut]), full.iloc[:cut])


def test_longer_candles_are_built_from_five_minutes(monkeypatch):
    from quantlab.research import setup_s3
    i = pd.date_range("2025-01-06 09:00", periods=4, freq="5min").append(pd.DatetimeIndex(["2025-01-07 09:05"]))
    m5 = pd.DataFrame({"open": [1, 2, 3, 4, 9], "high": [5, 9, 6, 7, 9], "low": [1, 0, 2, 3, 8], "close": [2, 3, 4, 5, 8], "volume": [1] * 5}, index=i)
    monkeypatch.setattr(setup_s3.store, "load", lambda s, t: m5)
    x = setup_s3.candles("WIN$N", "M15")
    assert len(x) == 3 and list(x.iloc[0]) == [1, 9, 0, 4, 3] and x.index[1] == pd.Timestamp("2025-01-06 09:15")
