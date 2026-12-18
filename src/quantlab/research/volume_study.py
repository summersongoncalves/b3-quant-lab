"""Event study: what happens after a candle with ABNORMAL volume (WIN, WDO, 5 min)?

Rules fixed BEFORE looking at any result (pre-registered):
  - relative volume = candle volume / median volume of the SAME clock time over
    the previous RELVOL_DAYS sessions (volume is U-shaped during the day, so a
    09:00 candle is only compared with other 09:00 candles)
  - abnormal candle = relative volume >= ABNORMAL, labelled 09:15-17:30, with a
    body (close != open). Its direction = candle colour.
  - trade measured: in the candle's direction, entry at the NEXT candle's open,
    moves after HORIZONS candles (15, 30, 60 min), same day only
  - baseline: every normal-volume candle of the same window, same direction rule
  - context splits (all decided now):
      intensity 2-3x / 3-5x / 5x+
      VWAP: candle in the direction of its side of the daily VWAP ("a favor":
            green candle above VWAP / red below) or against it
      level: candle range touches a high or low of the previous LEVEL_DAYS
             sessions (no contract roll in between)
      morning (< 13:00) / afternoon; first abnormal candle of the day
  - excluded days: incomplete sessions, opening gap above the 99th percentile,
    and contract-roll days (calendar, see roll_days)
  - holdout never read (store.load excludes it)
"""

import json
from datetime import datetime, time

import numpy as np
import pandas as pd

from quantlab.config import REPORTS_DIR
from quantlab.data import store
from quantlab.research.setup_s1 import allowed_days
from quantlab.research.sniper_study import _stats
from quantlab.strategies._helpers import vwap

RELVOL_DAYS = 20
ABNORMAL = 2.0
INTENSITY = [(2, 3, "2-3x"), (3, 5, "3-5x"), (5, np.inf, "5x ou mais")]
WINDOW = (time(9, 15), time(17, 30))
HORIZONS = [3, 6, 12]  # candles of 5 min
LEVEL_DAYS = 5
MORNING_END = time(13, 0)
# Round trip in points: B3 fees both sides + 1 tick of slippage each side
# (market entry at the next open, market exit).
COST_POINTS = {"WIN": 2 * 0.25 / 0.20 + 2 * 5, "WDO": 2 * 1.20 / 10 + 2 * 0.5}


def roll_days(df: pd.DataFrame, symbol: str) -> set:
    """Day the continuous series switches contract, found by calendar window +
    largest opening gap inside it. WIN expires on the Wednesday closest to the
    15th of even months; WDO on the first business day of every month."""
    d = df.groupby(df.index.normalize()).agg(o=("open", "first"), c=("close", "last"))
    gap = (d["o"] - d["c"].shift()).abs()
    out = set()
    for (y, m), g in gap.groupby([gap.index.year, gap.index.month]):
        if symbol.startswith("WIN"):
            if m % 2:
                continue
            win = g[(g.index.day >= 10) & (g.index.day <= 20)]
        else:
            nxt = gap[(gap.index > g.index[-1])].head(2)
            win = pd.concat([g.tail(2), nxt]) if not g.empty else g
        if len(win.dropna()):
            out.add(win.idxmax())
    return out


def relative_volume(df: pd.DataFrame) -> pd.Series:
    v = df["volume"].astype(float)
    usual = v.groupby(df.index.time).transform(lambda s: s.rolling(RELVOL_DAYS).median().shift(1))
    return v / usual


def candles(symbol: str) -> tuple[pd.DataFrame, dict]:
    df = store.load(symbol, "M5")
    keep, audit = allowed_days(df)
    rolls = roll_days(df, symbol)
    keep = [d for d in keep if d not in rolls]
    audit["roll_days"] = sorted(str(d.date()) for d in rolls)

    day = df.index.normalize()
    out = pd.DataFrame(index=df.index)
    out["day"] = day.date.astype(str)
    out["rv"] = relative_volume(df)
    out["dir"] = np.sign(df["close"] - df["open"])
    out["vwap_side"] = np.sign(df["close"] - vwap(df, "D"))
    nxt_open = df["open"].groupby(day).shift(-1)
    for h in HORIZONS:
        out[f"h{h}"] = out["dir"] * (df["close"].groupby(day).shift(-h) - nxt_open)

    # Levels: highs/lows of the previous LEVEL_DAYS sessions with no roll in between.
    daily = df.groupby(day).agg(high=("high", "max"), low=("low", "min"))
    days = daily.index
    is_roll = pd.Series(days.isin(list(rolls)), index=days)
    touches = pd.Series(False, index=df.index)
    for j, d0 in enumerate(days):
        levels = []
        for k in range(1, LEVEL_DAYS + 1):
            if j - k < 0 or is_roll.iloc[j - k + 1: j + 1].any():
                break
            levels += [daily["high"].iloc[j - k], daily["low"].iloc[j - k]]
        if levels:
            bars = df.loc[day == d0]
            lv = np.array(levels)
            hit = ((bars["low"].to_numpy()[:, None] <= lv) & (bars["high"].to_numpy()[:, None] >= lv)).any(axis=1)
            touches.loc[bars.index] = hit
    out["level"] = touches

    t = df.index.time
    ok = (pd.Series(day, index=df.index).isin(keep)) & (t >= WINDOW[0]) & (t <= WINDOW[1]) & (out["dir"] != 0)
    out = out[ok & out["rv"].notna()]
    return out, audit


def run() -> dict:
    results = []
    for symbol in ("WIN$N", "WDO$N"):
        c, audit = candles(symbol)
        ev = c[c["rv"] >= ABNORMAL].copy()
        base = c[c["rv"] < ABNORMAL]
        if ev.empty or ev["dir"].nunique() < 2:
            raise ValueError(f"{symbol}: eventos vazios ou de uma cor só. Auditar.")
        ev["first"] = ~ev.duplicated("day")
        favor = ev["dir"] == ev["vwap_side"]
        morning = ev.index.time < MORNING_END
        groups = {
            "todos os candles de volume anormal": ev,
            "candles normais (comparação)": base,
            **{f"intensidade {name}": ev[(ev["rv"] >= lo) & (ev["rv"] < hi)] for lo, hi, name in INTENSITY},
            "a favor da VWAP": ev[favor],
            "contra a VWAP": ev[~favor],
            "tocou máxima/mínima dos dias anteriores": ev[ev["level"]],
            "longe dos níveis": ev[~ev["level"]],
            "nível + a favor da VWAP": ev[ev["level"] & favor],
            "manhã": ev[morning],
            "tarde": ev[~morning],
            "primeiro do dia": ev[ev["first"]],
            "candle verde (compra)": ev[ev["dir"] > 0],
            "candle vermelho (venda)": ev[ev["dir"] < 0],
        }
        cols = [f"h{h}" for h in HORIZONS]
        table = {name: {col: _stats(g, col) for col in cols} for name, g in groups.items()}
        results.append({
            "symbol": symbol, "cost_points": COST_POINTS[symbol[:3]],
            "period": [c["day"].iloc[0], c["day"].iloc[-1]], "days": int(c["day"].nunique()),
            "events_per_day": len(ev) / c["day"].nunique(),
            "audit": {**audit, "green_share": float((ev["dir"] > 0).mean()), "level_share": float(ev["level"].mean()),
                      "favor_share": float(favor.mean())},
            "table": table,
        })
    out_dir = REPORTS_DIR / "estudos" / f"{datetime.now():%Y%m%d-%H%M%S}_volume_anormal"
    out_dir.mkdir(parents=True, exist_ok=True)
    result = {"study": "volume_anormal", "created": datetime.now().isoformat(timespec="seconds"),
              "params": {"relvol_days": RELVOL_DAYS, "abnormal": ABNORMAL, "window": [str(w) for w in WINDOW],
                         "horizons_candles": HORIZONS, "level_days": LEVEL_DAYS},
              "symbols": results}
    (out_dir / "report.json").write_text(json.dumps(result, indent=2, ensure_ascii=False, default=str), encoding="utf-8")
    (out_dir / "report.md").write_text(_markdown(result), encoding="utf-8")
    result["report_dir"] = str(out_dir)
    return result


def _markdown(r: dict) -> str:
    p = r["params"]
    lines = [
        "# Estudo de evento: candle de volume anormal (WIN e WDO, 5 min)",
        "",
        f"Gerado em {r['created']}. Holdout não usado.",
        "",
        "## Como ler",
        f"- **Volume anormal**: volume do candle ≥ {p['abnormal']:.0f}× a mediana do MESMO horário nos {p['relvol_days']} pregões anteriores.",
        "- **Movimento**: pontos a favor da cor do candle (verde = compra, vermelho = venda), entrando na abertura do candle seguinte.",
        "- **A favor da VWAP**: candle verde acima da VWAP ou vermelho abaixo dela.",
        "- **t (dias)**: média de cada dia como uma observação; acima de ~2 em módulo começa a ser difícil ser acaso.",
        "- Para valer a pena, a média precisa passar do **custo** (ida e volta, com deslizamento).",
    ]
    for s in r["symbols"]:
        a = s["audit"]
        lines += [
            "",
            f"## {s['symbol'][:3]} · {s['period'][0]} → {s['period'][1]} ({s['days']} dias) · custo {s['cost_points']:.2f} pts",
            "",
            f"Candles de volume anormal: **{s['events_per_day']:.1f} por dia**.",
            "",
            "| Grupo | n | 15 min | 30 min | 60 min | acerto 30 min | t (dias) 30 min |",
            "|---|---|---|---|---|---|---|",
        ]
        for name, row in s["table"].items():
            n = f"{row['h6']['n']:,}".replace(",", ".")
            lines.append(f"| {name} | {n} | {row['h3']['mean']:+.1f} | {row['h6']['mean']:+.1f} | {row['h12']['mean']:+.1f} | "
                         f"{row['h6']['hit']:.0%} | {row['h6']['t_days']:+.1f} |")
        lines += [
            "",
            "Auditoria: "
            f"{a['days_used']} dias usados de {a['days_total']} ({a['excluded_partial']} incompletos, {a['excluded_gap']} com gap grande, "
            f"rolagens por calendário: {len(a['roll_days'])}). Candles verdes: {a['green_share']:.0%}. "
            f"Tocaram nível: {a['level_share']:.0%}. A favor da VWAP: {a['favor_share']:.0%}.",
        ]
    lines += [
        "",
        "## Limitações",
        "- Série contínua sem lado do agressor: o volume não diz se foi compra ou venda, só a cor do candle.",
        "- Candles de volume anormal vêm em rajadas; o t por dia já trata isso, mas eventos do mesmo dia não são independentes.",
        "- Rolagem por calendário: o dia exato da troca de contrato é estimado pelo maior gap dentro da janela.",
    ]
    return "\n".join(lines) + "\n"
