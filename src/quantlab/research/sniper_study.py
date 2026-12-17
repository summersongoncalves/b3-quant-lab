"""Event study: what does price do right after a "sniper" (an aggressive order
that sweeps several price levels at once)?

Not a strategy and not a backtest. It answers one question first: after a
sweep, does price tend to CONTINUE in the sweep's direction, REVERT, or do
nothing measurable? Only a move clearly larger than the round-trip cost is
worth turning into a strategy.

Everything below is fixed before looking at results (pre-registered):
  - sniper     = aggressive order crossing >= MIN_LEVELS price levels
  - clusters   = same-side snipers less than CLUSTER_GAP_S apart count once
                 (the first one, which is the one you could react to)
  - entry      = price LATENCY_S seconds after the sniper (you are not that fast)
  - horizons   = HORIZONS seconds after entry
  - excluded   = first OPEN_SKIP_MIN minutes (opening auction noise) and
                 events without a full horizon before the close
  - holdout    = never read here (ticks.days excludes it)
"""

import json
from datetime import datetime

import numpy as np
import pandas as pd

from quantlab.backtest.instruments import for_symbol
from quantlab.config import REPORTS_DIR
from quantlab.data import ticks

# Futures (WIN/WDO): a sweep of 3+ levels happens many times a day.
# Stocks: the book is deep in ticks of R$0,01; audit of BBAS3 (04/12/2026) found
# 3+ level orders only ~4x/day and 2-level ~100x/day, so for stocks a sniper is
# 2+ levels. Fixed BEFORE looking at any result.
MIN_LEVELS = {"future": 3, "stock": 2}
LEVEL_BUCKETS = {
    "future": [(3, 3, "3 níveis"), (4, 5, "4-5 níveis"), (6, 9, "6-9 níveis"), (10, 10_000, "10+ níveis")],
    "stock": [(2, 2, "2 níveis"), (3, 3, "3 níveis"), (4, 10_000, "4+ níveis")],
}
# Stocks: regular session only. Trades after the closing call (~18:00) are
# crossed blocks, not order flow.
SESSION_END = {"future": None, "stock": "17:50"}
CLUSTER_GAP_S = 10
LATENCY_S = 1
HORIZONS = [10, 60, 300, 900]
OPEN_SKIP_MIN = 10
# Volume split in thirds of the symbol's own sniper sizes (contracts and shares
# are not comparable). Uses only the event itself, never what happened after.
VOLUME_TERCILES = ["vol terço baixo", "vol terço médio", "vol terço alto"]
RANDOM_PER_EVENT = 3
SEED = 7


def round_trip_cost_points(symbol: str, price: float = 0.0) -> float:
    """Slippage on both sides plus exchange fees, in price points (R$ per share for stocks)."""
    inst = for_symbol(symbol)
    slip = 2 * inst.slippage_ticks * inst.tick_size
    if inst.kind == "stock":
        return slip + 2 * inst.fee_rate_daytrade * price
    return slip + 2 * inst.fee_per_contract_daytrade / inst.point_value


def _price_grid(seconds: pd.DataFrame) -> tuple[int, np.ndarray]:
    """Last price at every second of the session (carried forward), indexed from the first second."""
    sec = ((seconds.index - pd.Timestamp(0)) // pd.Timedelta(seconds=1)).to_numpy()
    start = int(sec.min())
    grid = np.full(int(sec.max()) - start + 1, np.nan)
    grid[sec - start] = seconds["price"].to_numpy()
    return start, pd.Series(grid).ffill().to_numpy()


def day_events(symbol: str, day, rng: np.random.Generator) -> tuple[pd.DataFrame, pd.DataFrame]:
    kind = for_symbol(symbol).kind
    seconds, orders = ticks.load_day(symbol, day)
    if SESSION_END[kind]:
        end = pd.Timestamp(f"{day} {SESSION_END[kind]}")
        seconds = seconds[seconds.index < end]
        orders = orders[orders["time"] < end]
    if seconds.empty:
        return pd.DataFrame(), pd.DataFrame()
    start, px = _price_grid(seconds)
    first_ok = start + OPEN_SKIP_MIN * 60
    last_ok = start + len(px) - 1 - LATENCY_S - max(HORIZONS)
    if last_ok <= first_ok:  # truncated session
        return pd.DataFrame(), pd.DataFrame()

    snipers = orders[orders["levels"] >= MIN_LEVELS[kind]].copy()
    snipers["sec"] = snipers["time_msc"] // 1000
    snipers = snipers[(snipers["sec"] >= first_ok) & (snipers["sec"] <= last_ok)]
    # Same-side snipers in quick succession are one burst: keep the first.
    gap = snipers.groupby("side")["sec"].diff()
    snipers["cluster_start"] = gap.isna() | (gap >= CLUSTER_GAP_S)
    snipers["cluster_id"] = snipers.groupby("side")["cluster_start"].cumsum()
    burst = snipers.groupby(["side", "cluster_id"]).agg(burst_orders=("sec", "size"), burst_volume=("volume", "sum"))
    events = snipers[snipers["cluster_start"]].join(burst, on=["side", "cluster_id"])

    def forward(secs: np.ndarray, side: np.ndarray, ref: np.ndarray) -> dict:
        entry_idx = secs - start + LATENCY_S
        out = {"slip_during_latency": side * (px[entry_idx] - ref)}
        for h in HORIZONS:
            out[f"h{h}"] = side * (px[entry_idx + h] - px[entry_idx])
        return out

    ev = events[["time", "side", "levels", "volume", "trades", "last", "burst_orders", "burst_volume"]].reset_index(drop=True)
    ev = ev.assign(day=str(day), **forward(events["sec"].to_numpy(), events["side"].to_numpy(), events["last"].to_numpy()))

    # Baseline: random moments of the same day with a random side.
    n = max(len(ev), 1) * RANDOM_PER_EVENT
    rnd_secs = rng.integers(first_ok, last_ok + 1, n)
    rnd_side = rng.choice([-1, 1], n)
    base = pd.DataFrame({"day": str(day), **forward(rnd_secs, rnd_side, px[rnd_secs - start])})
    return ev, base


def _bucket(values: pd.Series, buckets) -> pd.Series:
    labels = pd.Series(pd.NA, index=values.index, dtype="object")
    for lo, hi, name in buckets:
        labels[(values >= lo) & (values <= hi)] = name
    return labels


def _stats(df: pd.DataFrame, col: str) -> dict:
    """Mean move per event, hit rate and a t-stat that treats each DAY as one
    observation (events on the same day are not independent)."""
    x = df[col].dropna()
    daily = df.groupby("day")[col].mean().dropna()
    t = daily.mean() / (daily.std(ddof=1) / np.sqrt(len(daily))) if len(daily) > 2 and daily.std() > 0 else 0.0
    return {"n": int(len(x)), "days": int(len(daily)), "mean": float(x.mean()) if len(x) else 0.0,
            "median": float(x.median()) if len(x) else 0.0, "hit": float((x > 0).mean()) if len(x) else 0.0,
            "t_days": float(t)}


def run(symbol: str) -> dict:
    research_days = ticks.days(symbol)
    if not research_days:
        raise FileNotFoundError(f"Sem ticks de {symbol}. Rode: quantlab fetch-ticks {symbol} --start 2026-01-01")
    rng = np.random.default_rng(SEED)
    parts = [day_events(symbol, d, rng) for d in research_days]
    events = pd.concat([p[0] for p in parts], ignore_index=True)
    base = pd.concat([p[1] for p in parts], ignore_index=True)
    if events.empty or events["side"].nunique() < 2:
        raise ValueError(f"{symbol}: os ticks não têm o lado do agressor (série contínua?). "
                         "Use o contrato real, ex. WINZ26, gravado diariamente.")
    kind = for_symbol(symbol).kind
    avg_price = float(events["last"].mean())
    cost = round_trip_cost_points(symbol, avg_price)

    events["level_bucket"] = _bucket(events["levels"], LEVEL_BUCKETS[kind])
    events["volume_bucket"] = pd.qcut(events["volume"].rank(method="first"), 3, labels=VOLUME_TERCILES)
    cols = [f"h{h}" for h in HORIZONS]

    table = {"todos": {c: _stats(events, c) for c in cols}, "aleatório": {c: _stats(base, c) for c in cols}}
    for _, _, name in LEVEL_BUCKETS[kind]:
        table[name] = {c: _stats(events[events["level_bucket"] == name], c) for c in cols}
    for name in VOLUME_TERCILES:
        table[name] = {c: _stats(events[events["volume_bucket"] == name], c) for c in cols}
    table["compra (side +1)"] = {c: _stats(events[events["side"] == 1], c) for c in cols}
    table["venda (side -1)"] = {c: _stats(events[events["side"] == -1], c) for c in cols}

    by_month = {}
    events["month"] = pd.to_datetime(events["day"]).dt.strftime("%Y-%m")
    for m, g in events.groupby("month"):
        by_month[m] = {c: round(float(g[c].mean()), 4) for c in ("h60", "h300")}

    result = {
        "study": "sniper", "symbol": symbol, "dataset": ticks.dataset_id(symbol),
        "created": datetime.now().isoformat(timespec="seconds"),
        "research_days": len(research_days), "first_day": str(research_days[0]), "last_day": str(research_days[-1]),
        "holdout_from": str(ticks.holdout_start(symbol)),
        "kind": kind, "unit": "R$/ação" if kind == "stock" else "pontos",
        "params": {"min_levels": MIN_LEVELS[kind], "cluster_gap_s": CLUSTER_GAP_S, "latency_s": LATENCY_S,
                   "horizons_s": HORIZONS, "open_skip_min": OPEN_SKIP_MIN, "session_end": SESSION_END[kind]},
        "avg_price": avg_price,
        "cost_round_trip_points": cost,
        "audit": {
            "events_buy_share": float((events["side"] == 1).mean()),
            "volume_tercile_cuts": [float(v) for v in events["volume"].quantile([1 / 3, 2 / 3])],
            "days_without_events": len(research_days) - int(events["day"].nunique()),
        },
        "events_per_day": len(events) / len(research_days),
        "slip_during_latency": _stats(events, "slip_during_latency"),
        "table": table, "by_month": by_month,
    }
    out_dir = REPORTS_DIR / "estudos" / f"{datetime.now():%Y%m%d-%H%M%S}_sniper_{result['dataset']}"
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "report.json").write_text(json.dumps(result, indent=2, ensure_ascii=False), encoding="utf-8")
    (out_dir / "report.md").write_text(_markdown(result), encoding="utf-8")
    result["report_dir"] = str(out_dir)
    return result


def _markdown(r: dict) -> str:
    cost = r["cost_round_trip_points"]
    hz = r["params"]["horizons_s"]
    unit = r["unit"]
    a = r["audit"]
    label = {10: "10 s", 60: "1 min", 300: "5 min", 900: "15 min"}
    lines = [
        f"# Estudo de evento: snipers em {r['symbol']}",
        "",
        f"Pesquisa: {r['research_days']} pregões ({r['first_day']} → {r['last_day']}). "
        f"Holdout a partir de {r['holdout_from']}, não usado. Gerado em {r['created']}.",
        "",
        "## Como ler",
        f"- **Sniper**: ordem agressora que atravessou {r['params']['min_levels']}+ preços no mesmo milissegundo. "
        f"Rajadas do mesmo lado com menos de {r['params']['cluster_gap_s']} s entre si contam uma vez só.",
        f"- **Movimento**: {unit} que o preço andou **a favor do sniper**, medidos a partir de {r['params']['latency_s']} s depois dele "
        "(o seu tempo de reação). Positivo = continuou; negativo = voltou.",
        f"- **Custo de ida e volta**: {cost:.3f} {unit}. Uma vantagem só existe se o movimento médio for maior que isso "
        "(seguindo o sniper) ou menor que o negativo disso (operando contra).",
        "- **t (dias)**: estatística t usando a média de cada dia como uma observação. Acima de ~2 em módulo começa a ser difícil ser acaso.",
        "",
        f"Snipers por dia (depois de juntar rajadas): **{r['events_per_day']:.0f}**. "
        f"Movimento que acontece durante o seu 1 s de atraso: **{r['slip_during_latency']['mean']:+.3f} {unit}** em média.",
        "",
        "## Auditoria dos dados",
        f"- Eventos de compra: {a['events_buy_share']:.0%} | venda: {1 - a['events_buy_share']:.0%} (os dois lados precisam existir).",
        f"- Pregões sem nenhum evento: {a['days_without_events']}.",
        f"- Cortes dos terços de volume: {a['volume_tercile_cuts'][0]:,.0f} e {a['volume_tercile_cuts'][1]:,.0f}.".replace(",", "."),
        f"- Fim do pregão usado: {r['params']['session_end'] or 'sessão inteira'}.",
        "",
        f"## Movimento médio depois do sniper ({unit}, a favor do sniper)",
        "",
        "| Grupo | n | " + " | ".join(label[h] for h in hz) + " | acerto 5 min | t (dias) 5 min |",
        "|---|---|" + "---|" * len(hz) + "---|---|",
    ]
    for name, row in r["table"].items():
        cells = " | ".join(f"{row[f'h{h}']['mean']:+.3f}" for h in hz)
        lines.append(f"| {name} | {row['h60']['n']:,} | {cells} | {row['h300']['hit']:.0%} | {row['h300']['t_days']:+.1f} |".replace(",", "."))
    lines += [
        "",
        f"## Estabilidade por mês (movimento médio, {unit})",
        "",
        "| Mês | 1 min | 5 min |",
        "|---|---|---|",
        *[f"| {m} | {v['h60']:+.3f} | {v['h300']:+.3f} |" for m, v in r["by_month"].items()],
        "",
        "## Limitações",
        "- Ordem agressora aproximada por milissegundo + lado: duas ordens no mesmo ms viram uma.",
        "- Série contínua (WIN$N/WDO$N): na rolagem de contrato o preço salta; o efeito é pequeno em horizontes de minutos.",
        "- Sem corretora: não dá para separar quem é o sniper (institucional, HFT, varejo em pânico).",
        "- É um estudo descritivo. Se algo passar do custo, ainda precisa virar estratégia e passar pela validação completa.",
    ]
    return "\n".join(lines) + "\n"
