import numpy as np
import pandas as pd

from quantlab.research import padrao_v
from quantlab.research.padrao_v import detect


def _path(*points, step=10):
    """1-minute candles walking in straight lines through `points`, 10 points per candle."""
    c = [float(points[0])] * 80
    for a, b in zip(points, points[1:]):
        n = max(1, round(abs(b - a) / step))
        c += list(np.linspace(a, b, n + 1)[1:])
    c = np.array(c)
    o = np.r_[c[0], c[:-1]]
    idx = pd.date_range("2026-03-02 09:00", periods=len(c), freq="min")
    return pd.DataFrame({"open": o, "high": np.maximum(o, c) + 5, "low": np.minimum(o, c) - 5, "close": c}, index=idx)


# starts at 1500, bottom 1000, top 1300, V tip 900, second leg to 1250, pullback to 1050, up again
GOOD = (1500, 1000, 1300, 900, 1250, 1050, 1250)


def _signals(df, **k):
    f = detect(df, **k)
    return f[f["status"] == "sinal"]


def test_finds_the_v_and_its_points():
    df = _path(*GOOD)
    s = _signals(df)
    assert len(s) == 1
    v = s.iloc[0]
    assert v.side == 1
    assert [df["low"].iloc[v[k]] for k in ("L0", "L1", "L2")] == [995, 895, 1045]
    assert [df["high"].iloc[v[k]] for k in ("H0", "H1")] == [1305, 1255]
    assert v.L0 < v.H0 < v.L1 < v.H1 < v.L2 < v.end


def test_mirror_gives_the_sell():
    df = _path(*(3000 - p for p in GOOD))
    s = _signals(df)
    assert list(s["side"]) == [-1]


def test_needs_the_previous_bottom_to_be_lost():
    assert _signals(_path(1500, 1000, 1300, 1050, 1250, 1100, 1250)).query("side == 1").empty


def test_needs_the_lost_bottom_to_be_recovered():
    assert _signals(_path(1500, 1000, 1300, 700, 960, 850, 960)).query("side == 1").empty


def test_pullback_beyond_90_percent_kills_it():
    f = detect(_path(1500, 1000, 1300, 900, 1250, 915, 1250))
    assert "devolveu mais de 90%" in set(f["status"]) and "sinal" not in set(f.query("side == 1")["status"])


def test_leaving_without_a_retest_is_not_a_signal():
    f = detect(_path(1500, 1000, 1300, 900, 2200))
    assert list(f.query("side == 1")["status"]) == ["foi embora sem reteste"]


def test_restart_forgets_the_old_legs():
    df = _path(*GOOD)
    tip = int(df["low"].argmin())
    assert _signals(df, restart=[tip - 5]).empty


def test_never_uses_a_later_candle():
    """Cutting the data right after any signal must give the same shapes up to there."""
    rng = np.random.default_rng(3)
    c = 100000 + np.cumsum(rng.normal(0, 40, 6000)).round()
    o = np.r_[c[0], c[:-1]]
    df = pd.DataFrame({"open": o, "high": np.maximum(o, c) + rng.integers(0, 40, 6000), "low": np.minimum(o, c) - rng.integers(0, 40, 6000),
                       "close": c}, index=pd.date_range("2026-03-02", periods=6000, freq="min"))
    full = detect(df)
    assert (full["status"] == "sinal").sum() > 10
    for end in full["end"].iloc[::7]:
        pd.testing.assert_frame_equal(detect(df.iloc[:end + 1]), full[full["end"] <= end].reset_index(drop=True), check_dtype=False)


def test_detector_reports_no_outcome():
    assert not {"points", "exit", "hit"} & set(detect(_path(*GOOD)).columns)
    assert padrao_v.MAX_PULL == 0.9
