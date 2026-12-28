"""Setup S3 (a friend of the user, 2026-12-27): "volumão", the big-volume candle.

Source: the Profit file OK.psf (indicator _SmartBar) and two short videos of the
friend's MT5 screen (WING27, 1 minute). What the friend says:
  video 1 (21/12): "começou pelo volumão, lá o doji; chegou lá embaixo, o volumão
           chegou de novo, acabou a festa, acabou a venda"
  video 2 (22/12): "olha só que pavio bonito, o volumão, absorção; vai tocar e
           vai embora"

Coloring (read from the file, checked against both videos candle by candle):
volume / 60-candle average of volume (current candle included, contracts):
  >= 350% red, >= 250% orange, >= 150% yellow, >= 50% white, below: blue.
The comparison operator at the exact limit is assumed to be >=.

Rules fixed BEFORE looking at any result. "Volumão" = orange or red (>= 250%).
  fim do movimento: a volumão P, then at least MIN_GAP candles later on the same
      day another volumão E that makes the new low since P, with a fall from P's
      high to E's low of at least MOVE_X times E's range. Buy at the next open.
      The latest earlier volumão that fits those conditions is P.
  absorção: a volumão whose lower wick is at least WICK of its range. Buy at the
      next open.
  absorção + toque: same candle; first price must trade one candle range above
      its high, then come back and touch the high. Buy limit there, once, same
      day. Dead if the candle's low breaks first. Filled only if price trades
      1 tick through the order.
  Every rule has its mirror for selling. A candle that qualifies for both sides
  is skipped.
  stop: 1 tick beyond the extreme of the volumão. Target: 1x the risk (main) and
  2x (second reading). The friend stated no stop or target, so these are ours.
  control "extremo sem volume": a candle with volume below 150% that makes the
      60-candle low (or high) of the day, same entry, stop and target. If the
      volume matters, the setup must beat this.
  baseline: every trade copied to the same clock minute of a random day, same
      side, same stop distance.
  main test: WIN, 1 minute. WDO 1 min and both at 5 min are replications.
  entries until 60 min before the last candle; flat at the last candle; one trade
  at a time per rule; stop and target in the same candle count as stop; on the
  entry candle only the stop counts. Market orders and stops slip 1 tick, limit
  orders do not. Same excluded days as S1. Holdout never read.

Measurement fix AFTER the first run (2026-12-27; rules unchanged): with 1-minute
candles the stop is often smaller than one candle, and "stop first when in doubt"
pushed even the random copy down to a 34% hit rate at 1x risk. At 1 minute the
exits now follow the per-second prices, so nothing is guessed. The 5-minute runs
have no per-second history and keep the pessimistic rule. Also added: the move
15, 30 and 60 min after entry with no stop or target.
"""

import json
from datetime import datetime

import numpy as np
import pandas as pd

from quantlab.backtest.instruments import for_symbol
from quantlab.config import REPORTS_DIR
from quantlab.data import store, ticks
from quantlab.research.setup_s1 import allowed_days
from quantlab.research.sniper_study import _stats

VOL_MEAN = 60
LIMITS = [(350, "vermelha"), (250, "laranja"), (150, "amarela"), (50, "branca"), (0, "azul")]
BIG = 250
MIN_GAP = 10
MOVE_X = 2
WICK = 0.5
EXTREME_BARS = 60
LAST_ENTRY_MIN = 60
GOLD_EMA = 150  # estimated from the video frame, used only as a split
SEED = 21
DRIFT_MIN = (15, 30, 60)
RULES = ["fim do movimento", "absorção", "absorção + toque", "controle: extremo sem volume"]


def volume_pct(volume: pd.Series) -> pd.Series:
    return volume / volume.rolling(VOL_MEAN).mean() * 100


def color(pct: float) -> str:
    return next((name for limit, name in LIMITS if pct >= limit), "sem cor")


def _exit(o, h, l, c, i, entry, stop, target, tick, fine=None, limit_at=None):
    """Long exit from candle i on. Returns (exit price, exit index, reason).
    `fine` = (candle number of each second, price) follows the per-second path."""
    if fine is not None:
        bar, px = fine
        a = int(np.searchsorted(bar, i))
        if limit_at is not None:  # the order fills inside candle i, not at its open
            hit = np.nonzero(px[a:] <= limit_at)[0]
            a += int(hit[0]) if len(hit) and bar[a + hit[0]] == i else 0
        path = px[a:]
        done = np.nonzero((path <= stop) | (path >= target))[0]
        if len(done):
            q, k = path[done[0]], int(bar[a + done[0]])
            return (min(q, stop - tick), k, "stop") if q <= stop else (target, k, "alvo")
        return c[-1] - tick, len(o) - 1, "fim do dia"
    for k in range(i, len(o)):
        if k > i and o[k] <= stop:
            return o[k] - tick, k, "stop"
        if l[k] <= stop:
            return stop - tick, k, "stop"
        if k > i and h[k] >= target:
            return max(o[k], target), k, "alvo"
    return c[-1] - tick, len(o) - 1, "fim do dia"


def _signals(o, h, l, c, pct, rule):
    """(candle index, stop reference) for buys on one day's arrays."""
    big = pct >= BIG
    rng = h - l
    out = []
    if rule.startswith("controle"):
        for i in range(EXTREME_BARS, len(o)):
            if pct[i] < 150 and rng[i] > 0 and l[i] < l[i - EXTREME_BARS:i].min():
                out.append(i)
        return out
    idx = np.nonzero(big & (rng > 0))[0]
    for i in idx:
        if rule == "fim do movimento":
            for p in idx[idx <= i - MIN_GAP][::-1]:
                if l[i] < l[p:i].min() and h[p] - l[i] >= MOVE_X * rng[i]:
                    out.append(i)
                    break
        elif min(o[i], c[i]) - l[i] >= WICK * rng[i]:
            out.append(i)
    return out


def _day(o, h, l, c, pct, tick, last_entry, rule, r_mult, skip=(), fine=None):
    trades, free = [], 0
    for i in _signals(o, h, l, c, pct, rule):
        if i in skip or i + 1 >= len(o):
            continue
        stop = l[i] - tick
        entry_at = None
        if rule == "absorção + toque":
            level, away = h[i], False
            for k in range(i + 1, last_entry + 1):
                if away and l[k] <= level - tick:  # checked first: a candle that fills and breaks is a loss
                    entry_at, entry = k, min(o[k], level)
                    break
                if l[k] < l[i]:
                    break
                away = away or h[k] >= level + (h[i] - l[i])
        elif i + 1 <= last_entry:
            entry_at, entry = i + 1, o[i + 1] + tick
        if entry_at is None or entry_at < free or entry <= stop:
            continue
        risk = entry - stop
        px, k, reason = _exit(o, h, l, c, entry_at, entry, stop, entry + r_mult * risk, tick, fine,
                              level - tick if rule == "absorção + toque" else None)
        trades.append({"signal": i, "bar": entry_at, "entry": entry, "exit": px, "exit_bar": k, "risk": risk, "reason": reason})
        free = k + 1
    return trades


def seconds_match(b: dict, fine) -> bool:
    """On some contract-roll days the seconds and the candles come from different
    contracts, thousands of points apart. Such a day is unusable."""
    bar, px = fine
    inside = (px >= b["low"][bar]) & (px <= b["high"][bar])
    return len(px) > 0 and inside.mean() >= 0.99


def candles(symbol: str, timeframe: str) -> pd.DataFrame:
    """Stored candles; 10 and 15 minutes are built from the 5-minute ones."""
    if timeframe not in ("M10", "M15"):
        return store.load(symbol, timeframe)
    how = {"open": "first", "high": "max", "low": "min", "close": "last", "volume": "sum"}
    return store.load(symbol, "M5").resample(f"{timeframe[1:]}min").agg(how).dropna(subset=["open"])


class Dataset:
    """Per-day arrays, so each rule runs without slicing the frame again."""

    def __init__(self, symbol: str, timeframe: str):
        df = candles(symbol, timeframe)
        self.symbol, self.timeframe, self.inst = symbol, timeframe, for_symbol(symbol)
        keep, self.audit = allowed_days(df)
        pct = volume_pct(df["volume"].astype(float))
        gold = df["close"].ewm(span=GOLD_EMA, adjust=False).mean()
        day = df.index.normalize()
        self.pct, self.minute = pct, df.index.hour * 60 + df.index.minute
        self.step = int(timeframe[1:])
        self.days = {}
        if timeframe == "M1":
            with_ticks = set(ticks.days(symbol))
            self.audit["no_ticks"] = sum(d.date() not in with_ticks for d in keep)
            keep = [d for d in keep if d.date() in with_ticks]
        self.audit["days_used"] = len(keep)
        keep = set(keep)
        for d, pos in pd.Series(np.arange(len(df)), index=day).groupby(level=0):
            if d in keep:
                p = slice(pos.iloc[0], pos.iloc[-1] + 1)
                self.days[d.date()] = {**{k: df[k].to_numpy(float)[p] for k in ("open", "high", "low", "close", "volume")},
                                       "pct": pct.to_numpy()[p], "gold": gold.to_numpy()[p],
                                       "min": self.minute.to_numpy()[p]}
                if timeframe == "M1":
                    fine = self.days[d.date()]["fine"] = self._seconds(d.date())
                    if not seconds_match(self.days[d.date()], fine):
                        del self.days[d.date()]
                        self.audit.setdefault("ticks_other_contract", []).append(str(d.date()))
        self.audit["days_used"] = len(self.days)

    def _seconds(self, d):
        sec, _ = ticks.load_day(self.symbol, d)
        b = self.days[d]
        m = (sec.index.hour * 60 + sec.index.minute).to_numpy()
        bar = np.searchsorted(b["min"], m, side="right") - 1
        ok = (bar >= 0) & (b["min"][np.clip(bar, 0, None)] == m)
        return bar[ok], sec["price"].to_numpy(float)[ok]

    def cost(self) -> float:
        return 2 * self.inst.fee_per_contract_daytrade / self.inst.point_value


def _fine(b: dict, side: int):
    return (b["fine"][0], side * b["fine"][1]) if "fine" in b else None


def _drift(c, i, entry, step) -> dict:
    return {f"m{m}": (c[i + m // step - 1] - entry if i + m // step - 1 < len(c) else np.nan) for m in DRIFT_MIN}


def _oriented(b: dict, side: int):
    if side > 0:
        return b["open"], b["high"], b["low"], b["close"]
    return -b["open"], -b["low"], -b["high"], -b["close"]


def simulate(ds: Dataset, rule: str, r_mult: float) -> pd.DataFrame:
    tick, fee, rows = ds.inst.tick_size, ds.cost(), []
    for d, b in ds.days.items():
        last = len(b["open"]) - 1 - LAST_ENTRY_MIN // ds.step
        sig = {s: set(_signals(*_oriented(b, s), b["pct"], rule)) for s in (1, -1)}
        both = sig[1] & sig[-1]
        found = []
        for s in (1, -1):
            for t in _day(*_oriented(b, s), b["pct"], tick, last, rule, r_mult, both, _fine(b, s)):
                found.append((s, t))
        free = 0
        for s, t in sorted(found, key=lambda x: x[1]["bar"]):  # one trade at a time, both sides together
            if t["bar"] < free:
                continue
            free = t["exit_bar"] + 1
            i = t["signal"]
            points = t["exit"] - t["entry"] - fee
            rows.append({"day": d, "minute": int(b["min"][t["bar"]]), "signal_minute": int(b["min"][i]), "side": s,
                         "entry": s * t["entry"], "exit": s * t["exit"], "risk": t["risk"], "reason": t["reason"],
                         "gross": points + fee, "points": points, "r": points / t["risk"], "pct": b["pct"][i],
                         "with_gold": s * (b["close"][i] - b["gold"][i]) > 0,
                         **_drift(_oriented(b, s)[3], t["bar"], t["entry"], ds.step)})
    return pd.DataFrame(rows)


def random_copy(ds: Dataset, trades: pd.DataFrame, r_mult: float, rng) -> pd.DataFrame:
    tick, fee, rows = ds.inst.tick_size, ds.cost(), []
    names = list(ds.days)
    for t in trades.itertuples():
        for _ in range(20):
            d = names[rng.integers(len(names))]
            b = ds.days[d]
            i = int(np.searchsorted(b["min"], t.minute))
            if i < len(b["min"]) - 1:
                break
        o, h, l, c = _oriented(b, t.side)
        entry = o[i] + tick
        px, _, reason = _exit(o, h, l, c, i, entry, entry - t.risk, entry + r_mult * t.risk, tick, _fine(b, t.side))
        points = px - entry - fee
        rows.append({"day": d, "minute": t.minute, "side": t.side, "risk": t.risk, "reason": reason,
                     "gross": points + fee, "points": points, "r": points / t.risk, **_drift(c, i, entry, ds.step)})
    return pd.DataFrame(rows)


def _row(t: pd.DataFrame, ds: Dataset) -> dict:
    if len(t) < 2:
        return {"n": len(t)}
    s = _stats(t, "points")
    wins, losses = t.loc[t["points"] > 0, "points"].sum(), -t.loc[t["points"] < 0, "points"].sum()
    return {"n": s["n"], "hit": s["hit"], "gross": float(t["gross"].mean()), "net": s["mean"], "t": s["t_days"],
            **{f"m{m}": float(t[f"m{m}"].mean()) for m in DRIFT_MIN}, "t30": _stats(t, "m30")["t_days"],
            "avg_r": float(t["r"].mean()), "risk": float(t["risk"].median()), "pf": float(wins / losses) if losses else float("inf"),
            "brl": float(t["points"].sum() * ds.inst.point_value), "reasons": t["reason"].value_counts(normalize=True).round(3).to_dict()}


def study(symbol: str, timeframe: str) -> dict:
    ds = Dataset(symbol, timeframe)
    rng = np.random.default_rng(SEED)
    pct = pd.concat([pd.Series(b["pct"]) for b in ds.days.values()]).dropna()
    big = [(d, m) for d, b in ds.days.items() for m in b["min"][b["pct"] >= BIG]]
    audit = {**ds.audit, "period": [str(min(ds.days)), str(max(ds.days))],
             "colors": pct.map(color).value_counts(normalize=True).round(4).to_dict(),
             "big_per_day": len(big) / len(ds.days),
             "big_before_10h": float(np.mean([m < 600 for _, m in big])) if big else 0.0}
    rules, frames = {}, {}
    for rule in RULES:
        for r_mult in (1, 2):
            t = simulate(ds, rule, r_mult)
            res = {"all": _row(t, ds), "random": _row(random_copy(ds, t, r_mult, rng), ds) if len(t) else {"n": 0}}
            if len(t) and r_mult == 1:
                frames[rule] = t
                year = t["day"].map(lambda d: d.year)
                res["splits"] = {
                    "antes das 10h": _row(t[t["signal_minute"] < 600], ds), "10h em diante": _row(t[t["signal_minute"] >= 600], ds),
                    "compra": _row(t[t["side"] > 0], ds), "venda": _row(t[t["side"] < 0], ds),
                    "volume laranja (250-350%)": _row(t[t["pct"].between(BIG, 350, inclusive="left")], ds),
                    "volume vermelho (350%+)": _row(t[t["pct"] >= 350], ds),
                    "a favor da média de 150": _row(t[t["with_gold"]], ds), "contra a média de 150": _row(t[~t["with_gold"]], ds),
                    **({f"ano {y}": _row(t[year == y], ds) for y in sorted(year.unique())} if year.nunique() > 1 else {}),
                }
            rules[f"{rule} | {r_mult}R"] = res
    return {"symbol": symbol, "timeframe": timeframe, "audit": audit, "rules": rules, "frames": frames}


DATASETS = [("WIN$N", "M1"), ("WDO$N", "M1"), ("WIN$N", "M5"), ("WDO$N", "M5")]


def run() -> dict:
    results = [study(*d) for d in DATASETS]
    out_dir = REPORTS_DIR / "estudos" / f"{datetime.now():%Y%m%d-%H%M%S}_setup_s3"
    out_dir.mkdir(parents=True, exist_ok=True)
    for r in results:
        for rule, t in r.pop("frames").items():
            name = rule.replace("controle: ", "controle_").replace(" + ", "_").replace(" ", "_")
            t.to_csv(out_dir / f"trades_{r['symbol'][:3]}_{r['timeframe']}_{name}.csv", index=False)
    result = {"study": "setup_s3", "created": datetime.now().isoformat(timespec="seconds"), "results": results}
    (out_dir / "report.json").write_text(json.dumps(result, indent=2, ensure_ascii=False, default=str), encoding="utf-8")
    (out_dir / "report.md").write_text(_markdown(result), encoding="utf-8")
    result["report_dir"] = str(out_dir)
    return result


def _line(name: str, r: dict) -> str:
    if r.get("n", 0) < 2:
        return f"| {name} | {r.get('n', 0)} | | | | | | | |"
    n = f"{r['n']:,}".replace(",", ".")
    return (f"| {name} | {n} | {r['hit']:.0%} | {r['gross']:+.1f} | {r['net']:+.1f} | {r['avg_r']:+.2f} | "
            f"{r['pf']:.2f} | {r['t']:+.1f} | {r['m15']:+.1f} / {r['m30']:+.1f} / {r['m60']:+.1f} ({r['t30']:+.1f}) |")


def _markdown(r: dict) -> str:
    head = ["| Grupo | Operações | Acerto | Bruto (pts) | Líquido (pts) | Líquido (R) | Fator de lucro | t (dias) | Sem stop: 15 / 30 / 60 min (t 30) |",
            "|---|---|---|---|---|---|---|---|---|"]
    lines = ["# Setup S3: o \"volumão\" (candle colorido pelo volume)", "",
             f"Gerado em {r['created']}. Holdout não usado. Regras fixadas antes de rodar (ver `setup_s3.py`).", "",
             "- **Volumão:** volume do candle ≥ 250% da média de 60 candles (laranja ou vermelho).",
             "- **R:** o tamanho do risco (distância da entrada ao stop). +1R = ganhou o que arriscava.",
             "- **Aleatório:** mesma operação, no mesmo minuto do relógio de um dia sorteado.",
             "- **t (dias):** acima de ~2 é difícil ser acaso.",
             "- Bruto já inclui 1 tick de deslizamento em ordem a mercado e no stop; líquido desconta também as taxas."]
    for x in r["results"]:
        a = x["audit"]
        lines += ["", f"## {x['symbol'][:3]} {x['timeframe']} · {a['period'][0]} → {a['period'][1]} ({a['days_used']} dias)", "",
                  f"Volumões por dia: {a['big_per_day']:.1f}, sendo {a['big_before_10h']:.0%} antes das 10h. Cores: "
                  + ", ".join(f"{k} {v:.1%}" for k, v in a["colors"].items()) + ".", "", *head]
        for name, v in x["rules"].items():
            lines += [_line(f"**{name.replace(' | ', ' · alvo ')}**", v["all"]), _line("↳ aleatório", v["random"])]
        for name, v in x["rules"].items():
            if "splits" in v and not name.startswith("controle"):
                lines += ["", f"### {name.split(' | ')[0]} (alvo 1R) por recorte", "", *head, *[_line(k, s) for k, s in v["splits"].items()]]
        if a.get("ticks_other_contract"):
            lines += ["", "Dias fora porque segundos e candles vêm de contratos diferentes: " + ", ".join(a["ticks_other_contract"]) + "."]
    lines += ["", "## Limitações",
              "- O amigo não disse stop, alvo nem quando fica de fora: essa parte é escolha nossa.",
              "- As médias móveis do gráfico dele foram só estimadas pela imagem; a de ~150 entra apenas como recorte.",
              "- São 3 regras, 2 alvos e 4 bases: algum número bom por acaso é esperado."]
    return "\n".join(lines) + "\n"
