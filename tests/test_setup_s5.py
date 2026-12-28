from types import SimpleNamespace

import numpy as np
import pandas as pd

from quantlab.research.setup_s5 import trades, verdict


def _case(after, start="2026-03-02 10:00"):
    """Tip at candle 2 (low 900), signal at candle 4, then the candles in `after` as (open, high, low, close)."""
    bars = [(1000, 1005, 995, 1000), (1000, 1005, 995, 1000), (950, 955, 900, 950), (1000, 1005, 995, 1000), (1000, 1005, 995, 1000), *after]
    bars += [(after[-1][3],) * 4] * 70
    df = pd.DataFrame(bars, columns=["open", "high", "low", "close"], dtype=float, index=pd.date_range(start, periods=len(bars), freq="min"))
    b = {k: df[k].to_numpy() for k in df} | {"min": (df.index.hour * 60 + df.index.minute).to_numpy()}
    ds = SimpleNamespace(inst=SimpleNamespace(tick_size=5.0), cost=lambda: 2.0, step=1, days={df.index[0].date(): b})
    return ds, df


def _v(side=1, end=4):
    return pd.DataFrame([{"side": side, "L0": 0, "H0": 1, "L1": 2, "H1": 3, "L2": 3, "end": end, "status": "sinal"}])


def test_entry_stop_and_target():
    ds, df = _case([(1000, 1005, 995, 1000), (1000, 1200, 1000, 1200)])
    t = trades(ds, df, _v(), np.full(len(df), 100.0), 1).iloc[0]
    assert (t.entry, t.stop, t.risk) == (1005, 895, 110)            # next open + 1 tick, tip - 1 tick
    assert (t.exit, t.reason, t.points) == (1115, "alvo", 108)      # 1x the risk minus the fee
    assert trades(ds, df, _v(), np.full(len(df), 100.0), 2).iloc[0].reason == "fim do dia"


def test_stop_is_paid_with_slippage():
    ds, df = _case([(1000, 1005, 995, 1000), (1000, 1000, 850, 860)])
    t = trades(ds, df, _v(), np.full(len(df), 100.0), 1).iloc[0]
    assert (t.exit, t.reason) == (890, "stop")


def test_mirror_sell():
    ds, df = _case([(1000, 1005, 995, 1000), (1000, 1200, 1000, 1200)])
    neg = pd.DataFrame({"open": 3000 - df["open"], "high": 3000 - df["low"], "low": 3000 - df["high"], "close": 3000 - df["close"]})
    ds.days = {k: {q: neg[q].to_numpy() for q in neg} | {"min": b["min"]} for k, b in ds.days.items()}
    t = trades(ds, neg, _v(-1), np.full(len(df), 100.0), 1).iloc[0]
    assert (t.entry, t.stop, t.exit, t.points) == (1995, 2105, 1885, 108)


def test_hours_and_one_trade_at_a_time():
    after = [(1000, 1005, 995, 1000)] * 5
    ds, df = _case(after, "2026-03-02 09:30")
    assert trades(ds, df, _v(), np.full(len(df), 100.0), 1).empty   # entry at 09:35
    ds, df = _case(after, "2026-03-02 15:56")
    assert trades(ds, df, _v(), np.full(len(df), 100.0), 1).empty   # entry at 16:01
    ds, df = _case(after)
    assert len(trades(ds, df, pd.concat([_v(), _v(end=6)]), np.full(len(df), 100.0), 1)) == 1


def test_verdict_rule():
    def r(net, t, beaten):
        return {"targets": {"1:1": {"all": {"net": net, "t_total": t}, "random": {"net": {"beaten": beaten}}}}}
    assert verdict([r(5, 2.1, 0.5), r(3, 1, 0.96)], "1:1") == "aprovado"
    assert verdict([r(5, 1.5, 0.99), r(3, 1, 0.96)], "1:1") == "inconclusivo"
    assert verdict([r(50, 3, 1), r(-1, 0, 0)], "1:1") == "reprovado"
