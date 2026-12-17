"""Level-defense ("fantasma") detector and event study. Stocks only.

What trading videos call a "fantasma": a player who keeps trading at ONE price
without a visible queue there, so price cannot get through it. The claimed
trigger: when the player stops, price breaks that level, so trade the break.
MT5 has no broker IDs, so we detect the FOOTPRINT, not the player.

Rules fixed BEFORE looking at any result (pre-registered):

Defender trades at price P
  - support    (someone buying at P):  buyer-aggressed trades at P + inside-spread trades at P
  - resistance (someone selling at P): seller-aggressed trades at P + inside-spread trades at P
A defense is ACTIVE at P at second t when, over the last WINDOW_S seconds:
  1. at least MIN_PRINTS defender trades at P
  2. defender volume at P >= MIN_SHARE of all volume
  3. pinned: >= PIN_SHARE of all volume traded within P +- TOL_TICKS
  4. held: support -> no trade below P - TOL_TICKS (resistance: above P + TOL_TICKS)
  5. lasting: defender trades in both halves of the window
  6. one-sided: defender volume at P >= DOMINANCE x the largest volume of the
     OTHER aggressor side at any price within P +- TOL_TICKS. Without this an
     ordinary market bouncing between bid and ask looks like a defense.
  If P qualifies both ways (inside trades count for both), it is a defense
  against the side attacking more: more aggressive buying within +-TOL_TICKS
  -> resistance; more aggressive selling -> support; a tie -> neither.
  Checked every STEP_S seconds; per side only the strongest P counts.
Episode: active checks on the same P and side with gaps <= MERGE_GAP_S.
Outcome, from the end of the episode, within MAX_WAIT_S:
  - "rompeu":  first trade >= BREAK_TICKS past P on the defended side
  - "segurou": first trade >= BREAK_TICKS to the other side
  - "nada" (neither) or "ambíguo" (both in the same second): not traded
Measured trade: direction of the outcome (break -> through the level; held ->
with the defender), entry LATENCY_S after the outcome second, moves at HORIZONS.
Baseline: random moments and sides of the same days.
"""

import json
from datetime import datetime

import numpy as np
import pandas as pd

from quantlab.backtest.instruments import for_symbol
from quantlab.config import REPORTS_DIR
from quantlab.data import ticks
from quantlab.research.sniper_study import _price_grid, _stats, round_trip_cost_points

WINDOW_S = 120
STEP_S = 5
MIN_PRINTS = 15
MIN_SHARE = 0.25
PIN_SHARE = 0.70
TOL_TICKS = 2
DOMINANCE = 2.0
BREAK_TICKS = 3
MERGE_GAP_S = 30
MAX_WAIT_S = 600
OPEN_SKIP_MIN = 10
SESSION_END = "17:50"
LATENCY_S = 1
HORIZONS = [10, 60, 300, 900]
HIDDEN_SHARE = 0.5  # episode is "oculto" when >= half the defender volume printed inside the spread
# "Forte": set after seeing that the loose rules fire ~60x/day (detection
# only, before any outcome was measured). The two video cases had R$1.5-2.1M
# and 22-131 defender trades at the level.
STRONG_VALUE = 1_000_000
STRONG_PRINTS = 20
RANDOM_PER_EVENT = 3
SEED = 11

EPISODE_COLUMNS = ["defense", "price", "since", "start", "end", "def_vol", "def_prints", "inside_share",
                   "outcome", "outcome_sec", "direction"]


def _epoch(ts) -> int:
    return int((pd.Timestamp(ts) - pd.Timestamp(0)) // pd.Timedelta(seconds=1))


def _nbr_max(a: np.ndarray, r: int) -> np.ndarray:
    """For every price column, the max of a over columns within +-r."""
    out = a.copy()
    for k in range(1, r + 1):
        out[:, k:] = np.maximum(out[:, k:], a[:, :-k])
        out[:, :-k] = np.maximum(out[:, :-k], a[:, k:])
    return out


def detect_levels(lv: pd.DataFrame, tick: float, session_end_sec: int | None = None) -> pd.DataFrame:
    """Pure detector. lv = per (sec, price) activity as saved by ticks.price_activity."""
    if session_end_sec is not None:
        lv = lv[lv["sec"] < session_end_sec]
    if lv.empty:
        return pd.DataFrame(columns=EPISODE_COLUMNS)
    s0 = int(lv["sec"].min())
    S = int(lv["sec"].max()) - s0 + 1
    pmin = float(lv["price"].min())
    si = (lv["sec"] - s0).to_numpy()
    li = np.rint((lv["price"].to_numpy() - pmin) / tick).astype(int)
    L = int(li.max()) + 1

    checks = np.arange(OPEN_SKIP_MIN * 60 + WINDOW_S - 1, S, STEP_S)
    if len(checks) == 0:
        return pd.DataFrame(columns=EPISODE_COLUMNS)

    def window(col: str, length: int = WINDOW_S, offset: int = 0) -> np.ndarray:
        a = np.zeros((S, L))
        np.add.at(a, (si, li), lv[col].to_numpy())
        cs = np.vstack([np.zeros((1, L)), a.cumsum(axis=0)])
        hi = np.clip(checks + 1 - offset, 0, None)
        return cs[hi] - cs[np.clip(hi - length, 0, None)]

    buy_v, sell_v, ins_v = window("buy_vol"), window("sell_vol"), window("inside_vol")
    buy_n, sell_n, ins_n = window("buy_n"), window("sell_n"), window("inside_n")
    half = WINDOW_S // 2
    early = {c: window(c, half, half) for c in ("buy_n", "sell_n", "inside_n")}
    late = {c: window(c, half) for c in ("buy_n", "sell_n", "inside_n")}

    tot = buy_v + sell_v + ins_v
    tot_all = tot.sum(axis=1, keepdims=True)
    c = np.pad(tot.cumsum(axis=1), ((0, 0), (1, 0)))
    idx = np.arange(L)
    pin = c[:, np.minimum(idx + TOL_TICKS + 1, L)] - c[:, np.maximum(idx - TOL_TICKS, 0)]
    base = (tot_all > 0) & (pin >= PIN_SHARE * tot_all)

    low = np.full(S, np.inf)
    np.minimum.at(low, si, li)
    high = np.full(S, -np.inf)
    np.maximum.at(high, si, li)
    wmin = pd.Series(low).rolling(WINDOW_S, min_periods=1).min().to_numpy()[checks][:, None]
    wmax = pd.Series(high).rolling(WINDOW_S, min_periods=1).max().to_numpy()[checks][:, None]
    lvl = idx[None, :]

    sup_v, sup_n = buy_v + ins_v, buy_n + ins_n
    res_v, res_n = sell_v + ins_v, sell_n + ins_n
    common = lambda v, n, own: (base & (n >= MIN_PRINTS) & (v >= MIN_SHARE * tot_all)
                                & (early[own] + early["inside_n"] > 0) & (late[own] + late["inside_n"] > 0))
    sup_ok = common(sup_v, sup_n, "buy_n") & (wmin >= lvl - TOL_TICKS) & (sup_v >= DOMINANCE * _nbr_max(sell_v, TOL_TICKS))
    res_ok = common(res_v, res_n, "sell_n") & (wmax <= lvl + TOL_TICKS) & (res_v >= DOMINANCE * _nbr_max(buy_v, TOL_TICKS))
    # Inside-spread trades count for both sides. If P qualifies both ways, the
    # defense is against whichever side is ATTACKING more within +-TOL_TICKS.
    near = lambda a: (lambda c: c[:, np.minimum(idx + TOL_TICKS + 1, L)] - c[:, np.maximum(idx - TOL_TICKS, 0)])(
        np.pad(a.cumsum(axis=1), ((0, 0), (1, 0))))
    both = sup_ok & res_ok
    att_buy, att_sell = near(buy_v), near(sell_v)
    sup_ok &= ~both | (att_sell > att_buy)
    res_ok &= ~both | (att_buy > att_sell)

    rows = []
    for side, ok, v, n in ((1, sup_ok, sup_v, sup_n), (-1, res_ok, res_v, res_n)):
        score = np.where(ok, v, -1.0)
        best = score.argmax(axis=1)
        for ci in np.flatnonzero(score.max(axis=1) > 0):
            b = best[ci]
            rows.append((int(checks[ci]), side, int(b), float(v[ci, b]), int(n[ci, b]), float(ins_v[ci, b] / v[ci, b])))
    if not rows:
        return pd.DataFrame(columns=EPISODE_COLUMNS)
    act = pd.DataFrame(rows, columns=["t", "side", "lvl", "def_vol", "def_prints", "inside_share"])
    act = act.sort_values(["side", "lvl", "t"])
    act["ep"] = (act.groupby(["side", "lvl"])["t"].diff().fillna(np.inf) > MERGE_GAP_S).cumsum()
    ep = act.groupby("ep").agg(side=("side", "first"), lvl=("lvl", "first"), start=("t", "min"), end=("t", "max"),
                               def_vol=("def_vol", "max"), def_prints=("def_prints", "max"),
                               inside_share=("inside_share", "last"))

    out = []
    for e in ep.itertuples():
        a, b = e.end + 1, min(e.end + 1 + MAX_WAIT_S, S)
        down = np.flatnonzero(low[a:b] <= e.lvl - BREAK_TICKS)
        up = np.flatnonzero(high[a:b] >= e.lvl + BREAK_TICKS)
        brk, held = (down, up) if e.side == 1 else (up, down)
        b0 = a + brk[0] if len(brk) else None
        h0 = a + held[0] if len(held) else None
        if b0 is not None and (h0 is None or b0 < h0):
            outcome, sec, direction = "rompeu", b0, -e.side
        elif h0 is not None and (b0 is None or h0 < b0):
            outcome, sec, direction = "segurou", h0, e.side
        else:
            outcome, sec, direction = ("ambíguo" if b0 is not None else "nada"), None, 0
        out.append({
            "defense": "suporte" if e.side == 1 else "resistência",
            "price": round(pmin + e.lvl * tick, 6),
            "since": s0 + e.start - WINDOW_S + 1, "start": s0 + e.start, "end": s0 + e.end,
            "def_vol": e.def_vol, "def_prints": e.def_prints, "inside_share": e.inside_share,
            "outcome": outcome, "outcome_sec": None if sec is None else s0 + int(sec), "direction": direction,
        })
    return pd.DataFrame(out, columns=EPISODE_COLUMNS).sort_values("start").reset_index(drop=True)


def detect(symbol: str, day) -> pd.DataFrame:
    inst = for_symbol(symbol)
    if inst.kind != "stock":
        raise ValueError("Detector de defesa só para ações: a flag 'dentro do spread' só foi auditada nelas.")
    return detect_levels(ticks.load_levels(symbol, day), inst.tick_size, _epoch(f"{day} {SESSION_END}"))


def _forward(px: np.ndarray, start: int, secs: np.ndarray, side: np.ndarray) -> dict:
    entry = secs - start + LATENCY_S
    return {f"h{h}": side * (px[entry + h] - px[entry]) for h in HORIZONS}


def run(symbol: str) -> dict:
    research_days = ticks.days(symbol)
    missing = [d for d in research_days if not (ticks._dir(symbol) / f"{d}_p.parquet").exists()]
    if not research_days or missing:
        raise FileNotFoundError(f"Faltam arquivos _p de {symbol}. Rode: quantlab fetch-ticks {symbol} --start 2026-01-01")
    rng = np.random.default_rng(SEED)
    all_eps, events, base = [], [], []
    for d in research_days:
        eps = detect(symbol, d)
        eps["day"] = str(d)
        all_eps.append(eps)
        seconds, _ = ticks.load_day(symbol, d)
        seconds = seconds[seconds.index < pd.Timestamp(f"{d} {SESSION_END}")]
        start, px = _price_grid(seconds)
        last_ok = start + len(px) - 1 - LATENCY_S - max(HORIZONS)
        ev = eps[eps["outcome"].isin(["rompeu", "segurou"])].dropna(subset=["outcome_sec"])
        ev = ev[ev["outcome_sec"] <= last_ok].drop_duplicates(["outcome_sec", "direction"])
        if len(ev):
            secs = ev["outcome_sec"].to_numpy(dtype=np.int64)
            events.append(ev.assign(**_forward(px, start, secs, ev["direction"].to_numpy())))
        first_ok = start + OPEN_SKIP_MIN * 60
        if last_ok > first_ok:
            n = max(len(ev), 1) * RANDOM_PER_EVENT
            secs = rng.integers(first_ok, last_ok + 1, n)
            base.append(pd.DataFrame({"day": str(d), **_forward(px, start, secs, rng.choice([-1, 1], n))}))
    eps = pd.concat(all_eps, ignore_index=True)
    events = pd.concat(events, ignore_index=True) if events else pd.DataFrame()
    base = pd.concat(base, ignore_index=True)
    if events.empty or events["direction"].nunique() < 2:
        raise ValueError(f"{symbol}: eventos vazios ou de um lado só. Auditar os dados antes de seguir.")

    avg_price = float(eps["price"].mean())
    cost = round_trip_cost_points(symbol, avg_price)
    cols = [f"h{h}" for h in HORIZONS]
    is_strong = lambda df: (df["def_vol"] * df["price"] >= STRONG_VALUE) & (df["def_prints"] >= STRONG_PRINTS)
    brk = events[events["outcome"] == "rompeu"]
    held = events[events["outcome"] == "segurou"]
    groups = {
        "rompeu (todos)": brk,
        "aleatório": base,
        "rompeu, defesa forte": brk[is_strong(brk)],
        "segurou, defesa forte": held[is_strong(held)],
        "rompeu suporte → vende": brk[brk["defense"] == "suporte"],
        "rompeu resistência → compra": brk[brk["defense"] == "resistência"],
        "rompeu, defesa oculta (dentro do spread)": brk[brk["inside_share"] >= HIDDEN_SHARE],
        "rompeu, defesa agressora": brk[brk["inside_share"] < HIDDEN_SHARE],
        "segurou → a favor da defesa": held,
    }
    strong_eps = eps[is_strong(eps)]
    table = {name: {c: _stats(g, c) for c in cols} for name, g in groups.items()}
    brk_month = brk.assign(month=pd.to_datetime(brk["day"]).dt.strftime("%Y-%m"))
    by_month = {m: {c: round(float(g[c].mean()), 4) for c in ("h60", "h300")} for m, g in brk_month.groupby("month")}

    n_days = len(research_days)
    result = {
        "study": "fantasma", "symbol": symbol, "dataset": ticks.dataset_id(symbol),
        "created": datetime.now().isoformat(timespec="seconds"),
        "research_days": n_days, "first_day": str(research_days[0]), "last_day": str(research_days[-1]),
        "holdout_from": str(ticks.holdout_start(symbol)), "unit": "R$/ação",
        "params": {"window_s": WINDOW_S, "min_prints": MIN_PRINTS, "min_share": MIN_SHARE, "pin_share": PIN_SHARE,
                   "tol_ticks": TOL_TICKS, "dominance": DOMINANCE, "break_ticks": BREAK_TICKS,
                   "max_wait_s": MAX_WAIT_S, "latency_s": LATENCY_S, "horizons_s": HORIZONS,
                   "session_end": SESSION_END, "open_skip_min": OPEN_SKIP_MIN},
        "avg_price": avg_price, "cost_round_trip_points": cost,
        "episodes_per_day": len(eps) / n_days,
        "outcomes": eps["outcome"].value_counts(normalize=True).round(4).to_dict(),
        "strong_per_day": len(strong_eps) / n_days,
        "strong_outcomes": strong_eps["outcome"].value_counts(normalize=True).round(4).to_dict(),
        "audit": {
            "days_without_episodes": n_days - int(eps["day"].nunique()),
            "support_share": float((eps["defense"] == "suporte").mean()),
            "hidden_share": float((eps["inside_share"] >= HIDDEN_SHARE).mean()),
            "median_minutes": float(((eps["end"] - eps["since"]) / 60).median()),
        },
        "table": table, "by_month": by_month,
    }
    out_dir = REPORTS_DIR / "estudos" / f"{datetime.now():%Y%m%d-%H%M%S}_fantasma_{result['dataset']}"
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "report.json").write_text(json.dumps(result, indent=2, ensure_ascii=False), encoding="utf-8")
    (out_dir / "report.md").write_text(_markdown(result), encoding="utf-8")
    eps.to_csv(out_dir / "episodios.csv", index=False)
    result["report_dir"] = str(out_dir)
    return result


def _markdown(r: dict) -> str:
    p, a, unit, cost = r["params"], r["audit"], r["unit"], r["cost_round_trip_points"]
    label = {10: "10 s", 60: "1 min", 300: "5 min", 900: "15 min"}
    hz = p["horizons_s"]
    o = r["outcomes"]
    lines = [
        f"# Estudo de evento: defesas de preço (\"fantasma\") em {r['symbol']}",
        "",
        f"Pesquisa: {r['research_days']} pregões ({r['first_day']} → {r['last_day']}). "
        f"Holdout a partir de {r['holdout_from']}, não usado. Gerado em {r['created']}.",
        "",
        "## Como ler",
        f"- **Defesa**: em {p['window_s']} s, um preço concentrou {p['min_prints']}+ negócios do defensor "
        f"(≥{p['min_share']:.0%} do volume), o preço ficou preso em ±{p['tol_ticks']} ticks e o defensor teve "
        f"≥{p['dominance']:.0f}× o volume do atacante. Sem corretora: é a pegada, não o nome do player.",
        f"- **Rompeu**: depois da defesa, o preço passou {p['break_ticks']} ticks além do nível. **Segurou**: andou "
        f"{p['break_ticks']} ticks para o outro lado.",
        f"- **Movimento**: {unit} a favor do rompimento (ou da defesa, se segurou), a partir de {p['latency_s']} s depois.",
        f"- **Custo de ida e volta**: {cost:.3f} {unit}.",
        "- **t (dias)**: média de cada dia como uma observação. Acima de ~2 em módulo começa a ser difícil ser acaso.",
        "",
        f"Defesas por dia: **{r['episodes_per_day']:.1f}**. Desfecho: rompeu {o.get('rompeu', 0):.0%} · "
        f"segurou {o.get('segurou', 0):.0%} · nada {o.get('nada', 0):.0%} · ambíguo {o.get('ambíguo', 0):.0%}.",
        f"Defesas **fortes** (≥ R$ 1 milhão e ≥ 20 negócios no nível): **{r['strong_per_day']:.1f} por dia**. Desfecho: "
        f"rompeu {r['strong_outcomes'].get('rompeu', 0):.0%} · segurou {r['strong_outcomes'].get('segurou', 0):.0%}.",
        "",
        "## Auditoria dos dados",
        f"- Pregões sem nenhuma defesa: {a['days_without_episodes']}.",
        f"- Suporte {a['support_share']:.0%} · resistência {1 - a['support_share']:.0%} (os dois lados precisam existir).",
        f"- Defesas com metade ou mais do volume dentro do spread (ocultas): {a['hidden_share']:.0%}.",
        f"- Duração mediana de uma defesa: {a['median_minutes']:.1f} min.",
        f"- Pregão usado até {p['session_end']}; primeiros {p['open_skip_min']} min ignorados.",
        "",
        f"## Movimento médio depois do desfecho ({unit})",
        "",
        "| Grupo | n | " + " | ".join(label[h] for h in hz) + " | acerto 5 min | t (dias) 5 min |",
        "|---|---|" + "---|" * len(hz) + "---|---|",
    ]
    for name, row in r["table"].items():
        cells = " | ".join(f"{row[f'h{h}']['mean']:+.3f}" for h in hz)
        n = f"{row['h60']['n']:,}".replace(",", ".")
        lines.append(f"| {name} | {n} | {cells} | {row['h300']['hit']:.0%} | {row['h300']['t_days']:+.1f} |")
    lines += [
        "",
        f"## Estabilidade por mês (rompimentos, {unit})",
        "",
        "| Mês | 1 min | 5 min |",
        "|---|---|---|",
        *[f"| {m} | {v['h60']:+.3f} | {v['h300']:+.3f} |" for m, v in r["by_month"].items()],
        "",
        "## Limitações",
        "- Sem corretora: não dá para saber se é um player só (fantasma) ou vários.",
        "- Sem o tamanho do book: \"não forma fila\" é aproximado pelo volume concentrado num preço.",
        "- Preço medido pelo último negócio: parte de movimentos de 1 tick é bid-ask bounce.",
        "- Lista de cada defesa em episodios.csv.",
    ]
    return "\n".join(lines) + "\n"
