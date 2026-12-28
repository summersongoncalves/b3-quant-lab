import numpy as np
import pandas as pd

from quantlab.research.setup_s9 import CONTROL, LEG, TEST, TRAP, _find, _target, shapes


def _run(points, volumes, leg=8.0):
    """Closes in straight lines, 1 point a candle; one volume per candle of each stretch."""
    c, v = [float(points[0])], [1.0]
    for a, b, q in zip(points, points[1:], volumes):
        step = np.sign(b - a)
        c += list(np.arange(a, b, step) + step)
        v += [q] * abs(b - a)
    c, v = np.array(c, float), np.array(v, float)
    n = len(c)
    return _find(c + .5, c - .5, c, v, np.full(n, leg), [], np.zeros(n)), c


#        three falling waves (180, 160, 150), the break to 146, back above the line, a test, up again
FALL = [200, 180, 190, 160, 175, 150, 165, 146, 170, 152, 165]


def test_trap_and_low_volume_test():
    out, c = _run(FALL, [1, 1, 5, 1, 5, 1, 1, 1, 1, 1])
    trap = [x for x in out if x["rule"] == TRAP]
    assert len(trap) == 1
    t = trap[0]
    assert (c[t["L0"]], c[t["H0"]], c[t["L1"]]) == (150, 165, 146)
    assert t["line"] == 149.5 and c[t["end"]] == 150              # first close back above the line
    assert t["above"] == [159.5, 179.5]                           # bottoms of the waves before
    test = [x for x in out if x["rule"] == TEST]
    assert len(test) == 1 and c[test[0]["L2"]] == 152 and c[test[0]["end"]] == 160


def test_break_with_volume_is_only_the_control():
    out, _ = _run(FALL, [1, 1, 5, 1, 5, 1, 9, 1, 1, 1])
    assert [x["rule"] for x in out] == [CONTROL]                  # and no test after it


def test_test_needs_less_volume_and_must_hold_the_tip():
    assert TEST not in [x["rule"] for x in _run(FALL, [1, 1, 5, 1, 5, 1, 1, 1, 3, 1])[0]]
    lost = FALL[:9] + [140, 160]
    assert TEST not in [x["rule"] for x in _run(lost, [1, 1, 5, 1, 5, 1, 1, 1, .1, 1])[0]]


def test_no_trap_while_price_stays_below_the_line():
    assert _run(FALL[:8] + [148], [1, 1, 5, 1, 5, 1, 1, 1])[0] == []


def test_target_of_the_lesson_must_pay_the_risk():
    assert _target(100, 5, [102, 106, 120], "aula") == 106
    assert _target(100, 5, [102], "aula") is None
    assert _target(100, 5, [], "2:1") == 110


def test_uses_no_future_candle_and_mirrors():
    rng = np.random.default_rng(5)
    n = 12000
    c = 1000 + rng.normal(0, 3, n).cumsum()
    w = rng.uniform(.5, 4, (2, n))
    df = pd.DataFrame({"open": c, "high": c + w[0], "low": c - w[1], "close": c, "volume": rng.uniform(1, 9, n)},
                      index=pd.date_range("2025-01-06", periods=n, freq="min"))
    full = shapes(df, 1, 10)
    assert len(full) > 20 and set(full["rule"]) == {TRAP, TEST, CONTROL}
    part = shapes(df.iloc[:7000], 1, 10)
    pd.testing.assert_frame_equal(part, full[full["end"] < 7000].reset_index(drop=True))
    flip = df.assign(open=-df["open"], high=-df["low"], low=-df["high"], close=-df["close"])
    assert sorted(zip(shapes(flip, 1, 10)["end"], -shapes(flip, 1, 10)["side"])) == sorted(zip(full["end"], full["side"]))
    assert round(LEG, 2) == 1.35
