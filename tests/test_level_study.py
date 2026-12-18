import numpy as np
import pandas as pd

from quantlab.research.level_study import FEE, simulate

# One day of 5-minute candles, 10:00 to 16:50 (83 candles), price around R$ 20.
TIMES = pd.date_range("2026-05-04 10:00", "2026-05-04 16:50", freq="5min")


def _day(path_lows, path_highs):
    n = len(TIMES)
    low = np.full(n, 20.05)
    high = np.full(n, 20.10)
    for i, v in path_lows.items():
        low[i] = v
    for i, v in path_highs.items():
        high[i] = v
    close = (low + high) / 2
    return pd.DataFrame({"open": close, "high": high, "low": low, "close": close, "volume": 1000}, index=TIMES)


def _base(bottom=20.00, top=20.30):
    # bottom at candle 10 (10:50), rally to `top` at candle 14, then drift back
    lows = {10: bottom}
    highs = {14: top}
    return lows, highs


def test_buy_at_retest_hits_target():
    lows, highs = _base()
    lows[30] = 20.00          # retest of the bottom at 12:30
    highs[35] = 20.40         # later rally through the target (20.29)
    df = _day(lows, highs)
    t = simulate(df, "TEST", "compra", "limitada", "fundo marcado", [TIMES[0].normalize()])
    assert len(t) == 1
    r = t.iloc[0]
    assert r["entry"] == 20.01 and r["target"] == 20.29 and r["reason"] == "alvo"
    assert np.isclose(r["stop"], 19.94)  # 0.3% of 20.00 = 0.06
    expected = (20.29 - 20.01 - FEE * (20.01 + 20.29)) / 20.01 * 100
    assert np.isclose(r["points"], expected)


def test_no_trade_when_price_did_not_move_away():
    lows, highs = _base(top=20.10)   # rose only 0.5%, needs 2 x 0.3%
    lows[30] = 20.00
    df = _day(lows, highs)
    t = simulate(df, "TEST", "compra", "limitada", "fundo marcado", [TIMES[0].normalize()])
    assert t.empty


def test_stop_and_target_in_same_candle_counts_as_stop():
    lows, highs = _base()
    lows[30] = 20.00
    lows[32], highs[32] = 19.90, 20.40
    df = _day(lows, highs)
    t = simulate(df, "TEST", "compra", "limitada", "fundo marcado", [TIMES[0].normalize()])
    assert t.iloc[0]["reason"] == "stop (alvo no mesmo candle)"
    assert np.isclose(t.iloc[0]["exit"], t.iloc[0]["stop"] - 0.01)


def test_short_is_the_mirror():
    df = _day({}, {10: 20.40, 30: 20.40})  # top, fall to 20.05, retest of the top
    t = simulate(df, "TEST", "venda", "limitada", "fundo marcado", [TIMES[0].normalize()])
    assert len(t) == 1
    r = t.iloc[0]
    assert np.isclose(r["entry"], 20.39) and np.isclose(r["target"], 20.06) and np.isclose(r["stop"], 20.47)
    assert r["reason"] == "alvo" and r["points"] > 0


def test_nearest_resistance_target_uses_the_last_marked_top():
    # bottom 20.00 at candle 10, top 20.30 at 14, lower top 20.20 at 22, retest at 30
    df = _day({10: 20.00, 30: 20.00}, {14: 20.30, 22: 20.20, 33: 20.25})
    day = [TIMES[0].normalize()]
    near = simulate(df, "TEST", "compra", "limitada", "fundo marcado", day, "resistência").iloc[0]
    assert np.isclose(near["target"], 20.19) and near["reason"] == "alvo"
    far = simulate(df, "TEST", "compra", "limitada", "fundo marcado", day, "topo").iloc[0]
    assert np.isclose(far["target"], 20.29) and far["reason"] == "fim do dia"
    one = simulate(df, "TEST", "compra", "limitada", "fundo marcado", day, "1:1").iloc[0]
    assert np.isclose(one["target"], 20.01 + 0.07)
