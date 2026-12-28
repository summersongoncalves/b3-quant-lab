import numpy as np

from quantlab.research.setup_s6 import day_trade, verdict


def _day(changes, start=540, n=100):
    """5-minute day: range 1000-1100 in the first 3 candles, then flat at 1050 unless changed."""
    b = {k: np.full(n, 1050.0) for k in ("open", "high", "low", "close")} | {"min": start + 5 * np.arange(n)}
    b["high"][0], b["low"][1] = 1100, 1000
    for i, (o, h, l, c) in changes.items():
        for k, v in zip(("open", "high", "low", "close"), (o, h, l, c)):
            b[k][i:] = v if i == max(changes) else b[k][i:]
            b[k][i] = v
    return b


def test_enters_on_the_retest_not_on_the_breakout():
    b = _day({5: (1050, 1130, 1050, 1120), 6: (1120, 1140, 1110, 1130), 7: (1130, 1130, 1090, 1110), 8: (1110, 1320, 1110, 1310)})
    status, t = day_trade(b, 5, 5)
    assert status == "operou"
    assert (t["side"], t["break_bar"], t["bar"]) == (1, 5, 7)
    assert (t["entry"], t["stop"], t["target"]) == (1100, 995, 1300)
    assert (t["exit"], t["reason"]) == (1300, "alvo")


def test_touching_the_edge_without_trading_through_is_not_a_fill():
    b = _day({5: (1050, 1130, 1050, 1120), 6: (1120, 1140, 1100, 1130)})
    b["low"][7:] = 1100
    assert day_trade(b, 5, 5)[0] == "rompeu e não voltou"


def test_wick_outside_is_not_a_breakout():
    b = _day({5: (1050, 1200, 900, 1060)})
    b["high"][6:], b["low"][6:], b["close"][6:] = 1060, 1050, 1055
    assert day_trade(b, 5, 5)[0] == "não rompeu"


def test_stop_wins_when_the_entry_candle_reaches_it():
    b = _day({5: (1050, 1130, 1050, 1120), 6: (1120, 1400, 990, 1350)})
    t = day_trade(b, 5, 5)[1]
    assert (t["exit"], t["reason"]) == (990, "stop")                # stop 995 minus 1 tick of slippage


def test_mirror_sell():
    b = _day({5: (1050, 1050, 970, 980), 6: (980, 1010, 980, 990), 7: (990, 990, 780, 790)})
    t = day_trade(b, 5, 5)[1]
    assert (t["side"], -t["entry"], -t["stop"], -t["target"], t["reason"]) == (-1, 1000, 1105, 800, "alvo")


def test_late_open_is_skipped():
    assert day_trade(_day({5: (1050, 1130, 1050, 1120)}, start=600), 5, 5)[0] == "abertura fora das 09:00"


def test_verdict_rule():
    def r(net, t=0, beaten=0):
        return {"all": {"net": net, "t_total": t}, "random": {"net": {"beaten": beaten}}}
    assert verdict(r(5, 2.1, 0.96), r(1)) == "aprovado"
    assert verdict(r(5, 2.1, 0.96), r(-1)) == "inconclusivo"
    assert verdict(r(-1, 3, 1), r(9)) == "reprovado"


def test_opening_auction_that_ends_at_0902_still_counts():
    b = _day({5: (1050, 1130, 1050, 1120), 6: (1120, 1140, 1090, 1130)})
    b["min"] = b["min"].copy()
    b["min"][0] = 542
    assert day_trade(b, 5, 5)[0] == "operou"
