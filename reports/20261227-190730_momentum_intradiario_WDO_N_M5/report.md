# momentum_intradiario em WDO_N_M5

**Veredito automático: REJECTED**  
Intraday momentum: open-to-signal_time move continues to the close · day trade · gerado em 2026-12-27T19:07:30

## Critérios (definidos antes do teste)

- ✅ Sem look-ahead (sinal não usa dados futuros)
- ❌ Sharpe fora da amostra >= mínimo
- ✅ Trades suficientes fora da amostra
- ❌ Deflated Sharpe (descontando nº de tentativas)
- ❌ Maioria dos anos positiva
- ❌ Maioria dos parâmetros vizinhos positiva
- ❌ Continua positiva com custos 2x

## Resultado fora da amostra (walk-forward)

| Métrica | Valor |
|---|---|
| Período | 2023-08-01 → 2026-02-05 (629 dias) |
| P&L total / custos | R$ -5,662.20 / R$ 5,307.20 |
| Retorno anual acima do CDI | -2.3% |
| Sharpe / Sortino | -0.77 / -0.85 |
| Deflated Sharpe (40 tentativas no dataset) | 0.0% |
| Max drawdown | -8.1% |
| Trades / acerto / payoff | 428 / 45% / 1.03 |
| Profit factor | 0.84 |
| Exposição | 37% das barras |
| Custos / lucro bruto | 1495% |
| Sharpe com custos 2x | -1.49 |

Sharpe por ano: 2023: -1.91, 2024: -0.48, 2025: -0.8, 2026: -0.21

![equity](equity.png)

## Parâmetros escolhidos em cada janela

| Teste | Parâmetros | Sharpe no treino |
|---|---|---|
| 2023-08-01 → 2023-08-28 | `{'signal_time': '12:00', 'k': 1.0}` | -0.96 |
| 2023-08-29 → 2023-09-26 | `{'signal_time': '12:00', 'k': 0.0}` | -1.2 |
| 2023-09-27 → 2023-10-25 | `{'signal_time': '14:00', 'k': 1.0}` | -1.48 |
| 2023-10-26 → 2023-11-24 | `{'signal_time': '16:00', 'k': 1.0}` | -1.48 |
| 2023-11-27 → 2023-12-22 | `{'signal_time': '14:00', 'k': 1.0}` | -1.19 |
| 2023-12-26 → 2024-01-24 | `{'signal_time': '14:00', 'k': 1.0}` | -0.57 |
| 2024-01-25 → 2024-02-23 | `{'signal_time': '16:00', 'k': 0.5}` | 1.13 |
| 2024-02-26 → 2024-03-22 | `{'signal_time': '12:00', 'k': 0.0}` | 2.23 |
| 2024-03-25 → 2024-04-22 | `{'signal_time': '12:00', 'k': 1.0}` | 2.18 |
| 2024-04-23 → 2024-05-21 | `{'signal_time': '12:00', 'k': 1.0}` | 2.26 |
| 2024-05-22 → 2024-06-19 | `{'signal_time': '12:00', 'k': 1.0}` | 1.52 |
| 2024-06-20 → 2024-07-17 | `{'signal_time': '14:00', 'k': 0.0}` | -0.11 |
| 2024-07-18 → 2024-08-14 | `{'signal_time': '12:00', 'k': 1.0}` | 0.9 |
| 2024-08-15 → 2024-09-11 | `{'signal_time': '14:00', 'k': 0.5}` | 1.66 |
| 2024-09-12 → 2024-10-09 | `{'signal_time': '12:00', 'k': 1.0}` | 3.0 |
| 2024-10-10 → 2024-11-06 | `{'signal_time': '14:00', 'k': 0.5}` | 2.51 |
| 2024-11-07 → 2024-12-06 | `{'signal_time': '14:00', 'k': 0.0}` | 1.81 |
| 2024-12-09 → 2025-01-09 | `{'signal_time': '14:00', 'k': 0.0}` | 1.2 |
| 2025-01-10 → 2025-02-06 | `{'signal_time': '12:00', 'k': 0.5}` | 0.21 |
| 2025-02-07 → 2025-03-10 | `{'signal_time': '16:00', 'k': 0.0}` | 0.15 |
| 2025-03-11 → 2025-04-07 | `{'signal_time': '14:00', 'k': 1.0}` | 0.47 |
| 2025-04-08 → 2025-05-08 | `{'signal_time': '14:00', 'k': 1.0}` | 0.4 |
| 2025-05-09 → 2025-06-05 | `{'signal_time': '14:00', 'k': 0.5}` | 1.58 |
| 2025-06-06 → 2025-07-04 | `{'signal_time': '14:00', 'k': 0.0}` | 0.48 |
| 2025-07-07 → 2025-08-01 | `{'signal_time': '14:00', 'k': 0.0}` | 0.46 |
| 2025-08-04 → 2025-08-29 | `{'signal_time': '12:00', 'k': 1.0}` | 3.11 |
| 2025-09-01 → 2025-09-26 | `{'signal_time': '12:00', 'k': 1.0}` | 4.41 |
| 2025-09-29 → 2025-10-24 | `{'signal_time': '12:00', 'k': 0.5}` | 1.48 |
| 2025-10-27 → 2025-11-24 | `{'signal_time': '12:00', 'k': 1.0}` | 0.67 |
| 2025-11-25 → 2025-12-22 | `{'signal_time': '12:00', 'k': 0.5}` | 0.01 |
| 2025-12-23 → 2026-01-23 | `{'signal_time': '12:00', 'k': 0.5}` | 1.41 |
| 2026-01-26 → 2026-02-05 | `{'signal_time': '12:00', 'k': 0.0}` | 1.18 |

## Grade completa (amostra de pesquisa inteira, só para ver robustez)

| Parâmetros | Sharpe | Trades | Max DD |
|---|---|---|---|
| `{'signal_time': '12:00', 'k': 0.0}` | -0.34 | 681 | -8.2% |
| `{'signal_time': '12:00', 'k': 0.5}` | -0.2 | 506 | -6.5% |
| `{'signal_time': '12:00', 'k': 1.0}` | 0.08 | 338 | -4.8% |
| `{'signal_time': '14:00', 'k': 0.0}` | -0.67 | 683 | -6.1% |
| `{'signal_time': '14:00', 'k': 0.5}` | -0.35 | 490 | -4.8% |
| `{'signal_time': '14:00', 'k': 1.0}` | -0.54 | 335 | -3.9% |
| `{'signal_time': '16:00', 'k': 0.0}` | -1.0 | 682 | -6.0% |
| `{'signal_time': '16:00', 'k': 0.5}` | -0.85 | 488 | -4.4% |
| `{'signal_time': '16:00', 'k': 1.0}` | -1.04 | 335 | -4.7% |
