import pandas as pd

from quantlab.data.ticks import TICK_FLAG_BUY, TICK_FLAG_SELL, compact

BASE_MS = 1_796_400_000_000  # any whole second


def _ticks(rows):
    return pd.DataFrame(rows, columns=["time_msc", "last", "volume_real", "flags"])


def test_sweep_in_one_millisecond_becomes_one_order():
    raw = _ticks([
        # A buyer sweeps 100, 105 and 110 in the same millisecond.
        (BASE_MS + 10, 100.0, 10, TICK_FLAG_BUY),
        (BASE_MS + 10, 105.0, 20, TICK_FLAG_BUY),
        (BASE_MS + 10, 110.0, 30, TICK_FLAG_BUY),
        # A small seller in the same ms is a different order (other side).
        (BASE_MS + 10, 100.0, 1, TICK_FLAG_SELL),
        # Auction print with no aggressor is ignored for orders.
        (BASE_MS + 1500, 110.0, 500, 0),
    ])
    seconds, orders = compact(raw, tick_size=5)

    sweep = orders[orders["side"] == 1].iloc[0]
    assert (sweep["levels"], sweep["volume"], sweep["first"], sweep["last"]) == (3, 60, 100.0, 110.0)
    assert len(orders) == 1  # the 1-lot seller is below both thresholds
    assert seconds["buy_vol"].iloc[0] == 60 and seconds["sell_vol"].iloc[0] == 1
    assert seconds["price"].tolist() == [100.0, 110.0]
