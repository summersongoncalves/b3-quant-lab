"""Tick (trade-by-trade) history from MT5, compacted per day.

A full WIN day is ~1.3 million trades, too much to keep raw for a year. Each day
is reduced to two Parquet files under data/raw/ticks/<dataset>/:

  <date>_s.parquet  one row per second: last price and aggressive buy/sell volume
                    (enough to measure what price did after any event)
  <date>_o.parquet  aggressive ORDERS that crossed 2+ price levels or traded 50+
                    contracts (the candidates for "sniper" studies)
  <date>_p.parquet  volume and trade count per second AND price, split into
                    buyer-aggressed, seller-aggressed and "inside" trades
                    (the input of the ghost/defense detector)

"Inside" = MT5 flags BUY and SELL together (flags 1400). Audited on stocks
(BBSE3, PSSA3, 2026-11/12): 100% of them printed strictly inside the spread,
at a price nobody showed in the book (hidden order, direct cross or RLP).

An aggressive order is approximated as all trades with the same aggressor side
in the same millisecond: one order sweeping the book prints several trades with
one timestamp. Two different orders in the same millisecond would be merged,
which is rare and only makes events look bigger.

Times are broker server time (B3 local), like the bar data.

CAUTION: the continuous series (WIN$N, WDO$N) mark every trade as a buyer
aggression and have no bid/ask, so they carry no aggressor side; their orders
file comes out empty. Real contracts (WINZ26, WDOF27) have the side, but the
broker only serves them from about the current contract's start, and expired
contracts are not available at all. Side-aware history must be recorded daily.
"""

import json
from datetime import date, datetime, timedelta, timezone

import numpy as np
import pandas as pd

from quantlab.backtest.instruments import for_symbol
from quantlab.config import HOLDOUT_FRACTION, HOLDOUTS_FILE, RAW_DIR
from quantlab.data import store

TICK_FLAG_BUY, TICK_FLAG_SELL = 32, 64
MIN_ORDER_LEVELS, MIN_ORDER_VOLUME = 2, 50


def dataset_id(symbol: str) -> str:
    return store.dataset_id(symbol, "TICK")


def _dir(symbol: str):
    return RAW_DIR / "ticks" / dataset_id(symbol)


def compact(ticks: pd.DataFrame, tick_size: float) -> tuple[pd.DataFrame, pd.DataFrame]:
    """Raw MT5 trade ticks -> (per-second series, candidate aggressive orders)."""
    flags = ticks["flags"]
    buy, sell = (flags & TICK_FLAG_BUY) > 0, (flags & TICK_FLAG_SELL) > 0
    if len(ticks) > 1000 and not sell.any():
        # Continuous series (WIN$N, WDO$N) stamp every trade as a buy: the
        # aggressor side is lost. Only real contracts (WINZ26...) carry it.
        buy = sell = pd.Series(False, index=ticks.index)
    t = pd.DataFrame({
        "time_msc": ticks["time_msc"].to_numpy(),
        "price": ticks["last"].to_numpy(),
        "volume": ticks["volume_real"].to_numpy(),
        # +1 buyer aggressed, -1 seller aggressed, 0 unknown (auction/cross)
        "side": np.select([buy & ~sell, sell & ~buy], [1, -1], 0),
    })

    sec = t["time_msc"] // 1000
    seconds = pd.DataFrame({
        "price": t.groupby(sec)["price"].last(),
        "buy_vol": t["volume"].where(t["side"] == 1, 0).groupby(sec).sum(),
        "sell_vol": t["volume"].where(t["side"] == -1, 0).groupby(sec).sum(),
    })
    seconds.index = pd.to_datetime(seconds.index, unit="s")
    seconds.index.name = "time"

    aggressive = t[t["side"] != 0]
    orders = aggressive.groupby(["time_msc", "side"], sort=True).agg(
        trades=("price", "size"), volume=("volume", "sum"),
        first=("price", "first"), last=("price", "last"), low=("price", "min"), high=("price", "max"),
    ).reset_index()
    orders["levels"] = ((orders["high"] - orders["low"]) / tick_size).round().astype(int) + 1
    orders = orders[(orders["levels"] >= MIN_ORDER_LEVELS) | (orders["volume"] >= MIN_ORDER_VOLUME)]
    orders.insert(0, "time", pd.to_datetime(orders["time_msc"], unit="ms"))
    return seconds, orders.reset_index(drop=True)


def price_activity(ticks: pd.DataFrame) -> pd.DataFrame:
    """Raw MT5 trade ticks -> one row per (second, price) with volume/trades by type."""
    flags = ticks["flags"]
    buy, sell = (flags & TICK_FLAG_BUY) > 0, (flags & TICK_FLAG_SELL) > 0
    kind = np.select([buy & ~sell, sell & ~buy, buy & sell], ["buy", "sell", "inside"], "none")
    t = pd.DataFrame({"sec": ticks["time_msc"].to_numpy() // 1000, "price": ticks["last"].to_numpy(),
                      "kind": kind, "volume": ticks["volume_real"].to_numpy()})
    t = t[t["kind"] != "none"]
    g = t.groupby(["sec", "price", "kind"])["volume"].agg(["sum", "size"]).unstack("kind", fill_value=0)
    out = pd.DataFrame(index=g.index)
    for k in ("buy", "sell", "inside"):
        out[f"{k}_vol"] = g[("sum", k)] if ("sum", k) in g.columns else 0.0
        out[f"{k}_n"] = g[("size", k)] if ("size", k) in g.columns else 0
    return out.reset_index()


def fetch_day(symbol: str, day: date):
    """Download and compact one session. Returns None when the server has no trades for it."""
    import MetaTrader5 as mt5

    # The package reads naive datetimes as LOCAL time and converts to UTC; ticks
    # are stamped in server time, so ask in UTC to get the server-time day.
    start = datetime(day.year, day.month, day.day, tzinfo=timezone.utc)
    raw = mt5.copy_ticks_range(symbol, start, start + timedelta(days=1), mt5.COPY_TICKS_TRADE)
    if raw is None or len(raw) == 0:
        return None
    df = pd.DataFrame(raw)
    return (*compact(df, for_symbol(symbol).tick_size), price_activity(df))


def download(symbol: str, start: date, end: date, log=print) -> list[date]:
    """Fetch every weekday in [start, end] not stored yet. Returns the days saved."""
    from quantlab.data import mt5_source

    folder = _dir(symbol)
    folder.mkdir(parents=True, exist_ok=True)
    saved = []
    mt5_source.connect()
    import MetaTrader5 as mt5
    try:
        mt5.symbol_select(symbol, True)
        for day in pd.bdate_range(start, end).date:
            # Today's session is still running; saving it would freeze a partial day.
            # Days saved before the _p file existed are fetched again to add it.
            if day >= date.today() or (folder / f"{day}_p.parquet").exists():
                continue
            result = fetch_day(symbol, day)
            if result is None:
                log(f"{day}: sem negócios")
                continue
            seconds, orders, levels = result
            seconds.to_parquet(folder / f"{day}_s.parquet")
            orders.to_parquet(folder / f"{day}_o.parquet")
            levels.to_parquet(folder / f"{day}_p.parquet")
            saved.append(day)
            log(f"{day}: {len(seconds):,} segundos, {len(orders):,} ordens candidatas".replace(",", "."))
    finally:
        mt5.shutdown()
    return saved


def days(symbol: str, include_holdout: bool = False) -> list[date]:
    folder = _dir(symbol)
    all_days = sorted(date.fromisoformat(p.name[:10]) for p in folder.glob("*_s.parquet")) if folder.exists() else []
    cut = holdout_start(symbol)
    if cut is None or include_holdout:
        return all_days
    return [d for d in all_days if d < cut]


def load_day(symbol: str, day: date) -> tuple[pd.DataFrame, pd.DataFrame]:
    folder = _dir(symbol)
    return pd.read_parquet(folder / f"{day}_s.parquet"), pd.read_parquet(folder / f"{day}_o.parquet")


def load_levels(symbol: str, day: date) -> pd.DataFrame:
    return pd.read_parquet(_dir(symbol) / f"{day}_p.parquet")


def holdout_start(symbol: str) -> date | None:
    value = json.loads(HOLDOUTS_FILE.read_text()).get(dataset_id(symbol)) if HOLDOUTS_FILE.exists() else None
    return date.fromisoformat(value[:10]) if value else None


def freeze_holdout(symbol: str) -> date:
    """Like store.save: the most recent HOLDOUT_FRACTION of days is frozen once and never moves."""
    existing = holdout_start(symbol)
    if existing:
        return existing
    all_days = days(symbol, include_holdout=True)
    split = all_days[int(len(all_days) * (1 - HOLDOUT_FRACTION))]
    holdouts = json.loads(HOLDOUTS_FILE.read_text()) if HOLDOUTS_FILE.exists() else {}
    holdouts[dataset_id(symbol)] = split.isoformat()
    HOLDOUTS_FILE.write_text(json.dumps(holdouts, indent=2))
    return split
