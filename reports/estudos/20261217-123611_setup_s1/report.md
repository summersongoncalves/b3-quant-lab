# Setup S1: médias 9/21 + recuo à VWAP (WIN e WDO)

Gerado em 2026-12-17T12:36:11. Regras em `research/setups-do-usuario.md`. Holdout não usado. 1 contrato por operação.

## Resultado

| Ativo | Tempo | Período | Operações | Acerto | Empate | Média/op | Total | Sharpe | PSR | DSR |
|---|---|---|---|---|---|---|---|---|---|---|
| WIN | 5 min | 2023-03-28 → 2026-02-04 (704 dias) | 1305 | 47% | 52% | -7.9 pts (R$ -2) | R$ -2.722 | -1.41 | 1% | 0% |
| WIN | 1 min | 2026-02-10 → 2026-09-03 (139 dias) | 510 | 44% | 52% | -18.4 pts (R$ -4) | R$ -2.134 | -4.06 | 0% | 0% |
| WIN | 5 min (período do 1 min, saída no 1 min) | 2026-02-10 → 2026-09-03 (139 dias) | 285 | 42% | 52% | -24.2 pts (R$ -5) | R$ -1.522 | -3.69 | 0% |  |
| WDO | 5 min | 2023-04-10 → 2026-02-05 (697 dias) | 1175 | 26% | 61% | -1.1 pts (R$ -13) | R$ -15.800 | -8.87 | 0% | 0% |
| WDO | 1 min | 2026-02-13 → 2026-09-04 (137 dias) | 459 | 47% | 61% | -0.4 pts (R$ -6) | R$ -2.767 | -6.81 | 0% | 0% |
| WDO | 5 min (período do 1 min, saída no 1 min) | 2026-02-13 → 2026-09-04 (137 dias) | 241 | 44% | 61% | -0.5 pts (R$ -8) | R$ -1.813 | -6.57 | 0% |  |

- **Empate**: acerto mínimo para não perder dinheiro com o custo.
- **PSR**: probabilidade de o Sharpe verdadeiro ser maior que zero. **DSR**: o mesmo, descontando a sorte de ter testado 4 versões.
- A linha "período do 1 min" é só conferência: mesmo teste de 5 min, no período de 2026, com a saída checada minuto a minuto.

## Manhã × tarde

| Ativo | Tempo | Manhã: ops · acerto · média | Tarde: ops · acerto · média |
|---|---|---|---|
| WIN | 5 min | 986 · 45% · -12.4 pts | 319 · 51% · +6.0 pts |
| WIN | 1 min | 385 · 45% · -16.2 pts | 125 · 42% · -25.4 pts |
| WIN | 5 min (período do 1 min, saída no 1 min) | 211 · 42% · -25.1 pts | 74 · 43% · -21.7 pts |
| WDO | 5 min | 871 · 24% · -1.2 pts | 304 · 32% · -1.0 pts |
| WDO | 1 min | 317 · 42% · -0.6 pts | 142 · 58% · +0.1 pts |
| WDO | 5 min (período do 1 min, saída no 1 min) | 175 · 41% · -0.6 pts | 66 · 50% · -0.2 pts |

## Como as operações terminaram

- WIN 5 min: stop 50% · alvo 46% · stop (alvo no mesmo candle) 2% · fim do dia 2%
- WIN 1 min: stop 54% · alvo 44% · stop (alvo no mesmo candle) 1% · fim do dia 1%
- WIN 5 min (período do 1 min, saída no 1 min): stop 55% · alvo 42% · fim do dia 2% · stop (alvo no mesmo candle) 1%
- WDO 5 min: stop 64% · alvo 26% · stop (alvo no mesmo candle) 10% · fim do dia 0%
- WDO 1 min: stop 52% · alvo 47% · stop (alvo no mesmo candle) 1%
- WDO 5 min (período do 1 min, saída no 1 min): stop 54% · alvo 44% · stop (alvo no mesmo candle) 2% · fim do dia 0%

## Por ano (testes principais)

- WIN 5 min: 2023: 353 ops, 47%, -9.1 pts · 2024: 451 ops, 47%, -7.6 pts · 2025: 463 ops, 45%, -13.6 pts · 2026: 38 ops, 63%, +67.9 pts
- WIN 1 min: 2026: 510 ops, 44%, -18.4 pts
- WDO 5 min: 2023: 323 ops, 26%, -1.1 pts · 2024: 406 ops, 25%, -1.1 pts · 2025: 399 ops, 26%, -1.2 pts · 2026: 47 ops, 30%, -0.8 pts
- WDO 1 min: 2026: 459 ops, 47%, -0.4 pts

## Auditoria dos dados

- WIN 5 min: 704 de 716 dias usados (2 incompletos, 8 com gap > 2642 pts). Compras: 49% das operações.
- WIN 1 min: 139 de 144 dias usados (1 incompletos, 2 com gap > 4224 pts). Compras: 45% das operações.
- WIN 5 min (período do 1 min, saída no 1 min): 139 de 144 dias usados (1 incompletos, 2 com gap > 4224 pts). Compras: 44% das operações.
- WDO 5 min: 697 de 709 dias usados (2 incompletos, 8 com gap > 55 pts). Compras: 50% das operações.
- WDO 1 min: 137 de 142 dias usados (1 incompletos, 2 com gap > 55 pts). Compras: 46% das operações.
- WDO 5 min (período do 1 min, saída no 1 min): 137 de 142 dias usados (1 incompletos, 2 com gap > 55 pts). Compras: 52% das operações.

## Limitações
- Série contínua: as médias carregam o dia anterior; dias de rolagem com salto grande ficaram de fora.
- 5 min no histórico longo: sem dados de 1 min antes de fev/2026, stop e alvo no mesmo candle de 5 min contam como stop.
- Ordem limitada: assumimos execução quando o preço passa 1 tick além. Na vida real a fila pode não andar até você.
- Emolumentos aproximados. Imposto (20% do lucro em day trade) não entra.
