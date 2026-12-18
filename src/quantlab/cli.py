"""Command line entry point: `uv run quantlab <command>`."""

import argparse
import json
from datetime import datetime

from quantlab import strategies
from quantlab.backtest import engine
from quantlab.backtest.instruments import for_symbol
from quantlab.backtest.metrics import summarize
from quantlab.data import store


def _parse_params(items: list[str]) -> dict:
    out = {}
    for item in items or []:
        key, value = item.split("=", 1)
        try:
            out[key] = json.loads(value)
        except json.JSONDecodeError:
            out[key] = value
    return out


def cmd_symbols(args):
    from quantlab.data import mt5_source
    print("\n".join(mt5_source.list_symbols(args.pattern)))


def _fmt(ts) -> str:
    return ts.strftime("%d/%m/%Y %H:%M") if ts.hour or ts.minute else ts.strftime("%d/%m/%Y")


def _print_split(symbol: str, timeframe: str, full, research) -> None:
    """User-facing summary (in Portuguese) of how a dataset is split between research and holdout."""
    cut = store.holdout_start(symbol, timeframe)
    days = lambda d: d.index.normalize().nunique()
    holdout = full[full.index >= cut] if cut is not None else full.iloc[:0]
    print(f"  Total:     {len(full):>7,} barras · {days(full):,} pregões · {_fmt(full.index[0])} até {_fmt(full.index[-1])}".replace(",", "."))
    if len(research):
        print(f"  Pesquisa:  {len(research):>7,} barras · {days(research):,} pregões · {_fmt(research.index[0])} até {_fmt(research.index[-1])}".replace(",", "."))
    if len(holdout):
        print(f"  Holdout:   {len(holdout):>7,} barras · {days(holdout):,} pregões · a partir de {_fmt(cut)} (trancado)".replace(",", "."))


def cmd_fetch(args):
    from quantlab.data import mt5_source
    end = datetime.fromisoformat(args.end) if args.end else datetime.now()
    first_time = store.holdout_start(args.symbol, args.timeframe) is None
    df = mt5_source.fetch(args.symbol, args.timeframe, datetime.fromisoformat(args.start), end)
    df = store.save(df, args.symbol, args.timeframe)
    print(f"OK: {args.symbol} {args.timeframe} salvo em data/raw/")
    _print_split(args.symbol, args.timeframe, df, store.load(args.symbol, args.timeframe))
    if first_time:
        print("\nO holdout foi congelado agora e nunca mais muda. Nenhum agente pode usá-lo;")
        print("ele fica guardado para a prova final, que só roda quando você pedir.")
    print(f"\nPróximo passo: /ciclo {args.symbol} {args.timeframe} 1 daytrade (ou swing)")


def cmd_fetch_ticks(args):
    from quantlab.data import ticks
    end = datetime.fromisoformat(args.end).date() if args.end else datetime.now().date()
    ticks.download(args.symbol, datetime.fromisoformat(args.start).date(), end)
    stored = ticks.days(args.symbol, include_holdout=True)
    cut = ticks.freeze_holdout(args.symbol)
    research = ticks.days(args.symbol)
    print(f"\nOK: {len(stored)} pregões de ticks de {args.symbol} em data/raw/ticks/")
    print(f"  Pesquisa: {len(research)} pregões · Holdout (trancado): a partir de {cut:%d/%m/%Y}")


def cmd_study_sniper(args):
    from quantlab.research import sniper_study
    r = sniper_study.run(args.symbol)
    print(f"{r['research_days']} pregões · {r['events_per_day']:.0f} snipers/dia · custo {r['cost_round_trip_points']:.2f} pts")
    for name in ("todos", "aleatório"):
        row = r["table"][name]
        print(f"  {name:10} 1min {row['h60']['mean']:+.2f}  5min {row['h300']['mean']:+.2f}  15min {row['h900']['mean']:+.2f}  (t 5min {row['h300']['t_days']:+.1f})")
    print(f"relatório: {r['report_dir']}")


def cmd_detect_ghost(args):
    """List the defenses found in one day (works on any stored day, holdout included: detection only)."""
    import pandas as pd
    from quantlab.research import ghost_study
    eps = ghost_study.detect(args.symbol, datetime.fromisoformat(args.day).date())
    if eps.empty:
        print("nenhuma defesa encontrada")
        return
    hm = lambda s: "" if pd.isna(s) else pd.to_datetime(int(s), unit="s").strftime("%H:%M:%S")
    for e in eps.itertuples():
        print(f"{hm(e.since)}–{hm(e.end)}  {e.defense:<11} {e.price:>8.2f}  {e.def_prints:>4} negócios  "
              f"{e.def_vol:>9,.0f} vol  {e.inside_share:>4.0%} oculto  →  {e.outcome} {hm(e.outcome_sec)}".replace(",", "."))


def cmd_study_ghost(args):
    from quantlab.research import ghost_study
    r = ghost_study.run(args.symbol)
    print(f"{r['research_days']} pregões · {r['episodes_per_day']:.1f} defesas/dia · desfechos {r['outcomes']}")
    for name in ("rompeu (todos)", "aleatório"):
        row = r["table"][name]
        print(f"  {name:<15} n={row['h60']['n']:<6} 1min {row['h60']['mean']:+.3f}  5min {row['h300']['mean']:+.3f}  "
              f"15min {row['h900']['mean']:+.3f}  (t 5min {row['h300']['t_days']:+.1f})")
    print(f"relatório: {r['report_dir']}")


def cmd_study_s1(args):
    from quantlab.research import setup_s1
    r = setup_s1.run()
    for v in r["variants"]:
        s = v["summary"]
        print(f"{v['symbol'][:3]} {v['label']:<42} {s['trades']:>5} ops  acerto {s['win_rate']:.0%}  "
              f"média {s['avg_points']:+.1f} pts  total R$ {s['total_brl']:,.0f}  Sharpe {s['sharpe']:+.2f}".replace(",", "."))
    print(f"relatório: {r['report_dir']}")


def cmd_study_volume(args):
    from quantlab.research import volume_study
    r = volume_study.run()
    for s in r["symbols"]:
        print(f"{s['symbol'][:3]}: {s['days']} dias · {s['events_per_day']:.1f} candles de volume anormal/dia · custo {s['cost_points']:.2f} pts")
        for name in ("todos os candles de volume anormal", "candles normais (comparação)"):
            row = s["table"][name]
            print(f"  {name:<36} n={row['h6']['n']:<7} 15min {row['h3']['mean']:+.1f}  30min {row['h6']['mean']:+.1f}  "
                  f"60min {row['h12']['mean']:+.1f}  (t 30min {row['h6']['t_days']:+.1f})")
    print(f"relatório: {r['report_dir']}")


def cmd_study_s2(args):
    from quantlab.research import level_study
    r = level_study.run(level_study.TARGET_VARIANTS, "suporte_resistencia_alvos") if args.alvos else level_study.run()
    for v in r["variants"]:
        for label, s in (("", v["summary"]), ("  aleatório", v["random"])):
            if not s.get("trades"):
                continue
            name = label or f"{v['side']} · {v['source']} · alvo {v.get('target', 'topo')}"
            print(f"{name:<40} {s['trades']:>6} ops  acerto {s['win_rate']:.0%}  média {s['avg_pct']:+.3f}%  "
                  f"total R$ {s['total_brl']:,.0f}  t {s['t_days']:+.1f}".replace(",", "."))
    print(f"relatório: {r['report_dir']}")


def cmd_info(args):
    full = store.load(args.symbol, args.timeframe, include_holdout=True)
    research = store.load(args.symbol, args.timeframe)
    print(f"{args.symbol} {args.timeframe}")
    _print_split(args.symbol, args.timeframe, full, research)


def cmd_list(args):
    for name in strategies.available():
        s = strategies.load(name)
        print(f"{name:30} {s.timeframe:4} {'daytrade' if s.daytrade else 'swing':9} {s.description}")


def cmd_backtest(args):
    """Quick single run, for smoke tests. Not registered as a trial; use `validate` for research."""
    s = strategies.load(args.strategy)
    tf = args.timeframe or s.timeframe
    df = store.load(args.symbol, tf)
    params = _parse_params(args.param)
    result = engine.run(df, s.signals(df, **params), for_symbol(args.symbol), s.daytrade)
    summary = summarize(result)
    print(json.dumps({k: v for k, v in summary.items() if k not in ("skew", "kurtosis")}, indent=2, default=str))


def cmd_validate(args):
    from quantlab.research import pipeline
    r = pipeline.validate(args.strategy, args.symbol, args.timeframe, args.train_days, args.test_days)
    o = r["oos"]
    print(f"verdict: {r['verdict']}")
    print(f"OOS sharpe {o['sharpe']:.2f} | DSR {r['deflated_sharpe']:.1%} | trades {o['trades']} | max DD {o['max_drawdown']:.1%}")
    print("checks: " + ", ".join(f"{k}={'ok' if v else 'FAIL'}" for k, v in r["checks"].items()))
    print(f"report: {r['report_dir']}")


def cmd_holdout(args):
    from quantlab.research import pipeline
    entry = pipeline.holdout(args.strategy, args.symbol, _parse_params(args.param), args.timeframe, args.force)
    print(json.dumps(entry["summary"], indent=2, default=str))


def cmd_serve(args):
    import uvicorn
    uvicorn.run("quantlab.api:app", host="127.0.0.1", port=args.port, reload=args.reload)


def main():
    p = argparse.ArgumentParser(prog="quantlab")
    sub = p.add_subparsers(required=True)

    s = sub.add_parser("symbols", help="search symbols in MT5")
    s.add_argument("pattern")
    s.set_defaults(fn=cmd_symbols)

    s = sub.add_parser("fetch", help="download bars from MT5 into data/raw")
    s.add_argument("symbol")
    s.add_argument("timeframe", choices=["M1", "M5", "M15", "M30", "H1", "D1"])
    s.add_argument("--start", required=True)
    s.add_argument("--end")
    s.set_defaults(fn=cmd_fetch)

    s = sub.add_parser("fetch-ticks", help="download trade-by-trade history from MT5, compacted per day")
    s.add_argument("symbol")
    s.add_argument("--start", required=True)
    s.add_argument("--end")
    s.set_defaults(fn=cmd_fetch_ticks)

    s = sub.add_parser("study-sniper", help="event study: price after sweep orders (tick data)")
    s.add_argument("symbol")
    s.set_defaults(fn=cmd_study_sniper)

    s = sub.add_parser("detect-ghost", help="list price defenses ('fantasma') found in one day of a stock")
    s.add_argument("symbol")
    s.add_argument("day", help="YYYY-MM-DD")
    s.set_defaults(fn=cmd_detect_ghost)

    s = sub.add_parser("study-s1", help="user setup S1: EMA 9/21 + pullback to VWAP on WIN and WDO, 1 and 5 min")
    s.set_defaults(fn=cmd_study_s1)

    s = sub.add_parser("study-volume", help="event study: price after abnormal-volume candles on WIN and WDO (5 min)")
    s.set_defaults(fn=cmd_study_volume)

    s = sub.add_parser("study-s2", help="user setup S2: buy the retest of a bottom, sell at the top (10 stocks, 5 min)")
    s.add_argument("--alvos", action="store_true", help="second round: target at the nearest resistance and 1:1")
    s.set_defaults(fn=cmd_study_s2)

    s = sub.add_parser("study-ghost", help="event study: price after a level defense breaks or holds (stocks)")
    s.add_argument("symbol")
    s.set_defaults(fn=cmd_study_ghost)

    s = sub.add_parser("info", help="show a stored dataset")
    s.add_argument("symbol")
    s.add_argument("timeframe")
    s.set_defaults(fn=cmd_info)

    s = sub.add_parser("list", help="list strategies")
    s.set_defaults(fn=cmd_list)

    s = sub.add_parser("serve", help="read-only API for the web front end")
    s.add_argument("--port", type=int, default=8000)
    s.add_argument("--reload", action="store_true")
    s.set_defaults(fn=cmd_serve)

    for name, fn, help_ in [("backtest", cmd_backtest, "single quick run"),
                            ("validate", cmd_validate, "full validation + report"),
                            ("holdout", cmd_holdout, "one-shot final test on the holdout")]:
        s = sub.add_parser(name, help=help_)
        s.add_argument("strategy")
        s.add_argument("symbol")
        s.add_argument("--timeframe")
        if name in ("backtest", "holdout"):
            s.add_argument("--param", nargs="*", help="key=value overrides")
        if name == "validate":
            s.add_argument("--train-days", type=int)
            s.add_argument("--test-days", type=int)
        if name == "holdout":
            s.add_argument("--force", action="store_true")
        s.set_defaults(fn=fn)

    args = p.parse_args()
    args.fn(args)


if __name__ == "__main__":
    main()
