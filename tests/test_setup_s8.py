import numpy as np
import pandas as pd

from quantlab.research.padrao_v import detect, jump_starts, leg_size
from quantlab.research.setup_s8 import _find, shapes, turns, verdict


def _walk(points, wick=1.0):
    """Closes in straight lines through the given values, 1 point a candle, with small wicks."""
    c = [points[0]]
    for a, b in zip(points, points[1:]):
        c += list(np.arange(a, b, np.sign(b - a)) + np.sign(b - a))
    c = np.array(c + [c[-1] + 4, c[-1] + 8], float)          # leaves with two large candles
    return c + wick, c - wick, c


#       start, previous bottom, top, tip, second leg, then the range between 118 and 124, then the breakout
SHAPE = [140, 110, 130, 100, 124, 118, 123, 118, 122]


def _run(points, bars=10, day=None):
    h, l, c = _walk(points)
    leg = np.full(len(c), 8.0)
    return _find(h, l, c, leg, [], np.zeros(len(c)) if day is None else day(len(c)), bars), c


def test_range_breakout_after_the_v():
    out, c = _run(SHAPE)
    assert len(out) == 1
    v = out[0]
    assert (c[v["L0"]], c[v["L1"]], c[v["H1"]], c[v["L2"]]) == (110, 100, 124, 118)
    assert c[v["end"]] == 126                             # closes above the range's top (124 + wick)


def test_no_signal_when_the_range_is_short_or_deep_or_overnight():
    assert _run(SHAPE, bars=200)[0] == []
    assert _run([140, 110, 130, 100, 124, 108, 123, 108, 122])[0] == []      # gives back more than half
    assert _run(SHAPE, day=lambda n: np.arange(n) // (n - 4))[0] == []


def test_no_signal_without_losing_the_previous_bottom():
    assert _run([140, 110, 130, 115, 128, 123, 127, 123, 126])[0] == []


def _noise(n=20000):
    rng = np.random.default_rng(5)
    c = 1000 + rng.normal(0, 3, n).cumsum()
    w = rng.uniform(0.5, 4, (2, n))
    return pd.DataFrame({"open": c, "high": c + w[0], "low": c - w[1], "close": c, "volume": 1.0}, index=pd.date_range("2025-01-06", periods=n, freq="min"))


def test_uses_no_future_candle():
    df = _noise()
    full = shapes(df, 1, 6)
    assert len(full) > 5
    for cut in (7000, 15000):
        h, l, c = (df[k].to_numpy(float)[:cut] for k in ("high", "low", "close"))
        day = df.index.normalize().to_numpy()[:cut]
        part = _find(h, l, c, leg_size(h, l, 6), jump_starts(df), day, 20)
        want = full[(full["side"] > 0) & (full["end"] < cut)]
        assert [v["end"] for v in part] == want["end"].tolist() and [v["L2"] for v in part] == want["L2"].tolist()


def test_same_legs_as_the_original_detector():
    df = _noise()
    h, l, c = (df[k].to_numpy(float) for k in ("high", "low", "close"))
    known = {(v["L0"], v["H0"], v["L1"]) for v in turns(h, l, c, leg_size(h, l, 6), []).values()}
    old = detect(df, 6)
    old = old[old["side"] > 0]
    assert len(old) > 5 and {(v.L0, v.H0, v.L1) for v in old.itertuples()} <= known


def test_verdict_rule():
    def r(net, t=0, beaten=0):
        return {"targets": {"2:1": {"rows": {"x": {"net": net, "t_total": t}}, "random": {"x": {"net": {"beaten": beaten}}}}}}
    assert verdict(r(5, 2.1, 0.96), r(1), "x", "2:1") == "aprovado"
    assert verdict(r(5, 2.1, 0.96), r(-1), "x", "2:1") == "inconclusivo"
    assert verdict(r(-1, 3, 1), r(1), "x", "2:1") == "reprovado"
