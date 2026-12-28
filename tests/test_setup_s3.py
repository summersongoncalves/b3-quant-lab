import numpy as np
import pandas as pd

from quantlab.research.setup_s3 import _day, _signals, color, seconds_match, volume_pct


def _bars(n=80, price=1000.0):
    o = np.full(n, price)
    return o.copy(), o + 10, o - 10, o.copy(), np.full(n, 100.0)


def test_colors_follow_the_file():
    assert [color(x) for x in (400, 350, 250, 150, 50, 10)] == ["vermelha", "vermelha", "laranja", "amarela", "branca", "azul"]
    v = pd.Series([100.0] * 59 + [300.0])  # the current candle is part of the average
    assert np.isclose(volume_pct(v).iloc[-1], 300 / (6200 / 60) * 100)


def _exhaustion():
    o, h, l, c, pct = _bars()
    pct[5] = 300                                # first volumão, high 1010
    o[20:], h[20:], l[20:], c[20:] = 900, 910, 890, 900
    o[30], h[30], l[30], c[30], pct[30] = 890, 895, 860, 870, 300  # second volumão, new low
    o[31:], h[31:], l[31:], c[31:] = 875, 885, 865, 875
    return o, h, l, c, pct


def test_second_volumao_at_the_new_low_buys_the_next_open():
    o, h, l, c, pct = _exhaustion()
    h[40] = 910
    t = _day(o, h, l, c, pct, 5, 70, "fim do movimento", 1)
    assert len(t) == 1
    assert (t[0]["bar"], t[0]["entry"], t[0]["risk"]) == (31, 880, 25)  # stop 860 - 5
    assert t[0]["reason"] == "alvo" and t[0]["exit"] == 905


def test_stop_wins_when_both_are_hit_and_no_look_ahead():
    o, h, l, c, pct = _exhaustion()
    h[40], l[40] = 920, 850
    t = _day(o, h, l, c, pct, 5, 70, "fim do movimento", 1)
    assert t[0]["reason"] == "stop" and t[0]["exit"] == 850
    full = _signals(o, h, l, c, pct, "fim do movimento")
    assert full == _signals(o[:31], h[:31], l[:31], c[:31], pct[:31], "fim do movimento") == [30]


def test_absorption_touch_needs_to_leave_and_come_back():
    o, h, l, c, pct = _bars()
    o[10], h[10], l[10], c[10], pct[10] = 1000, 1010, 960, 1005, 300  # long lower wick, range 50
    o[11:], h[11:], l[11:], c[11:] = 1020, 1030, 1015, 1020
    assert _day(o, h, l, c, pct, 5, 70, "absorção + toque", 1) == []
    h[15] = 1060           # one range above the high
    l[20] = 1004           # comes back through 1010
    t = _day(o, h, l, c, pct, 5, 70, "absorção + toque", 1)
    assert len(t) == 1 and t[0]["bar"] == 20 and t[0]["entry"] == 1010 and t[0]["risk"] == 55
    l[20] = 940            # fills and breaks the stop in the same candle: a loss, not a skip
    t = _day(o, h, l, c, pct, 5, 70, "absorção + toque", 1)
    assert len(t) == 1 and t[0]["reason"] == "stop" and t[0]["exit"] == 950


def test_seconds_decide_what_was_hit_first():
    o, h, l, c, pct = _exhaustion()
    h[31], l[31] = 920, 850                       # entry candle touches both 855 and 905
    bar = np.array([31, 31, 31, 31])
    up_first = _day(o, h, l, c, pct, 5, 70, "fim do movimento", 1, fine=(bar, np.array([875.0, 906.0, 850.0, 875.0])))
    down_first = _day(o, h, l, c, pct, 5, 70, "fim do movimento", 1, fine=(bar, np.array([875.0, 850.0, 906.0, 875.0])))
    assert (up_first[0]["reason"], up_first[0]["exit"]) == ("alvo", 905)
    assert (down_first[0]["reason"], down_first[0]["exit"]) == ("stop", 850)


def test_day_with_seconds_from_another_contract_is_refused():
    o, h, l, c, _ = _bars()
    bar, px = np.arange(80), np.full(80, 1005.0)
    assert seconds_match({"high": h, "low": l}, (bar, px))
    assert not seconds_match({"high": h, "low": l}, (bar, px - 300))
