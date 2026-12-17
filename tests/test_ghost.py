import pandas as pd

from quantlab.data.ticks import price_activity
from quantlab.research.ghost_study import detect_levels

T0 = 1_000_000  # any epoch second


def _rows(sec, price, kind, volume=100):
    return {"sec": sec, "price": price, "kind": kind, "volume": volume}


def _levels(rows):
    """Build the _p table from simple (sec, price, kind, volume) rows."""
    flag = {"buy": 1336, "sell": 1368, "inside": 1400}
    raw = pd.DataFrame([{"time_msc": r["sec"] * 1000, "last": r["price"], "flags": flag[r["kind"]],
                         "volume_real": r["volume"]} for r in rows])
    return price_activity(raw)


def _warmup():
    # Quiet trading for the first 10 minutes (ignored by the detector).
    return [_rows(T0 + s, 10.02, "buy") for s in range(0, 720, 10)]


def test_support_defense_then_break_is_found():
    rows = _warmup()
    # 12:00 -> 15:00 after start: defender lifts 10.00 every second, sellers hit 9.99.
    for s in range(720, 900):
        rows.append(_rows(T0 + s, 10.00, "buy", 300))
        rows.append(_rows(T0 + s, 9.99, "sell", 100))
    # Defender gone: sellers push 3 ticks below.
    for k, s in enumerate(range(905, 960)):
        rows.append(_rows(T0 + s, round(9.98 - 0.01 * min(k, 5), 2), "sell"))
    eps = detect_levels(_levels(rows), 0.01)
    support = eps[(eps["defense"] == "suporte") & (eps["price"] == 10.00)]
    assert len(support) == 1
    e = support.iloc[0]
    assert e["outcome"] == "rompeu" and e["direction"] == -1
    assert e["outcome_sec"] == T0 + 906  # first trade at 9.97 (3 ticks below)


def test_hidden_resistance_counts_inside_spread_trades():
    rows = _warmup()
    for s in range(720, 900):
        rows.append(_rows(T0 + s, 10.00, "inside", 300))  # hidden seller printing inside the spread
        rows.append(_rows(T0 + s, 9.99, "buy", 100))
    for s in range(905, 930):
        rows.append(_rows(T0 + s, 10.03, "buy"))
    eps = detect_levels(_levels(rows), 0.01)
    res = eps[(eps["defense"] == "resistência") & (eps["price"] == 10.00)]
    assert len(res) == 1 and res.iloc[0]["outcome"] == "rompeu" and res.iloc[0]["inside_share"] > 0.9


def test_plain_bid_ask_bounce_is_not_a_defense():
    rows = _warmup()
    for s in range(720, 900):
        rows.append(_rows(T0 + s, 10.00, "buy", 100))
        rows.append(_rows(T0 + s, 9.99, "sell", 100))
    assert detect_levels(_levels(rows), 0.01).empty
