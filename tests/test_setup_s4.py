from types import SimpleNamespace

import numpy as np

from quantlab.research.setup_s4 import _simulate_day, anchored_vwap, retests


def _day(n=200, start=600):
    """Volumão at candle 5 around 1000, then price sits at 1050, above the line."""
    b = {k: np.full(n, 1050.0) for k in ("open", "high", "low", "close")}
    b["high"] += 5
    b["low"] -= 5
    b["volume"], b["pct"] = np.full(n, 1.0), np.full(n, 100.0)
    b["min"] = np.arange(start, start + n)
    b["open"][5], b["high"][5], b["low"][5], b["close"][5] = 1000, 1010, 980, 1010
    b["volume"][5], b["pct"][5] = 1000.0, 300.0
    return b


def _touch(b, i, close):
    b["low"][i], b["close"][i] = 1000.0, close


DS = SimpleNamespace(inst=SimpleNamespace(tick_size=5.0), cost=lambda: 0.0, step=1)


def test_line_starts_at_the_anchor():
    b = {"high": np.array([99, 12.0, 24]), "low": np.array([99, 6.0, 12]), "close": np.array([99, 9.0, 18]),
         "volume": np.array([50, 1.0, 3])}
    assert np.allclose(anchored_vwap(b, 1, 2), [9, (9 + 54) / 4])


def test_needs_ten_minutes_and_ten_oclock():
    b = _day()
    _touch(b, 12, 1050)                       # entry would be 8 minutes after: ignored
    assert retests(b, [5], 139) == []
    _touch(b, 14, 1050)                       # entry exactly 10 minutes after
    r = retests(b, [5], 139)
    assert [(x["bar"], x["side"], x["held"]) for x in r] == [(14, 1, True)]
    early = {**b, "min": b["min"] - 60}       # same day an hour earlier: before 10:00
    assert retests(early, [5], 139) == []


def test_broken_first_retest_spends_the_anchor():
    b = _day()
    _touch(b, 20, 1000)
    b["low"][30] = 1000
    r = retests(b, [5], 139)
    assert len(r) == 1 and not r[0]["held"]


def test_trade_uses_wick_stop_next_open_and_both_targets():
    b = _day()
    _touch(b, 20, 1050)
    b["high"][40], b["high"][60] = 1140, 1220
    _, one = _simulate_day(DS, "d", b, [5], 1)
    _, two = _simulate_day(DS, "d", b, [5], 2)
    assert (one[0]["minute"], one[0]["entry"], one[0]["stop"], one[0]["risk"]) == (621, 1055, 975, 80)
    assert one[0]["exit"] == 1135 and two[0]["exit"] == 1215


def test_sell_is_the_mirror():
    b = _day()
    m = {**b, "open": 2000 - b["open"], "high": 2000 - b["low"], "low": 2000 - b["high"], "close": 2000 - b["close"]}
    m["high"][20] = 1000
    _, t = _simulate_day(DS, "d", m, [5], 1)
    assert (t[0]["side"], t[0]["entry"], t[0]["stop"]) == (-1, 945, 1025)


def test_new_volumao_replaces_the_line_and_no_look_ahead():
    b = _day()
    _touch(b, 20, 1050)
    r = retests(b, [5, 18], 139)
    assert all(x["anchor"] != 5 for x in r)
    cut = {k: v[:23] for k, v in b.items()}
    assert retests(cut, [5], 22) == retests(b, [5], 139)


def test_no_entry_after_four_pm():
    b = _day(start=940)                       # candle 19 closes at 16:00
    _touch(b, 19, 1050)
    _, t = _simulate_day(DS, "d", b, [5], 1)
    assert t[0]["minute"] == 960              # 16:00 itself is allowed
    b = _day(start=941)
    _touch(b, 19, 1050)
    assert _simulate_day(DS, "d", b, [5], 1)[1] == []
    assert len(_simulate_day(DS, "d", b, [5], 1, None)[1]) == 1


def test_day_direction_filter():
    b = _day()
    _touch(b, 20, 1050)                       # buy signal closing at 1050
    for day_open, favor, contra in ((1040, 1, 0), (1060, 0, 1)):
        b["open"][0] = day_open
        assert len(_simulate_day(DS, "d", b, [5], 1, trend="favor")[1]) == favor
        assert len(_simulate_day(DS, "d", b, [5], 1, trend="contra")[1]) == contra


def test_fixed_stop_and_target_in_points():
    b = _day()
    _touch(b, 20, 1050)
    b["high"][60] = 1460                      # entry 1055 + 400 = 1455
    _, t = _simulate_day(DS, "d", b, [5], 4, stop_pts=100)
    assert (t[0]["stop"], t[0]["exit"], t[0]["reason"], t[0]["points"]) == (955, 1455, "alvo", 400)
    b["low"][40] = 950
    _, t = _simulate_day(DS, "d", b, [5], 4, stop_pts=100)
    assert (t[0]["exit"], t[0]["reason"], t[0]["points"]) == (950, "stop", -105)
