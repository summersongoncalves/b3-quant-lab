# rompimento_fechamento_10d em BBAS3_D1

**Veredito automático: REJECTED**  
Swing: close breakout of 10 closes, stop 1.5 ATR, target m*stop, risk-sized position, 5-close channel exit, time exit · swing · gerado em 2026-12-18T23:44:51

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
| Período | 2023-12-27 → 2025-12-15 (494 dias) |
| P&L total / custos | R$ -8,854.85 / R$ 4,308.71 |
| Retorno anual acima do CDI | -8.3% |
| Sharpe / Sortino | -0.94 / -0.94 |
| Deflated Sharpe (10 tentativas no dataset) | 3.1% |
| Max drawdown | -11.1% |
| Trades / acerto / payoff | 44 / 41% / 1.15 |
| Profit factor | 0.79 |
| Exposição | 43% das barras |
| Custos / lucro bruto | 95% |
| Sharpe com custos 2x | -1.18 |

Sharpe por ano: 2023: 0.0, 2024: -1.8, 2025: -0.18

![equity](equity.png)

## Parâmetros escolhidos em cada janela

| Teste | Parâmetros | Sharpe no treino |
|---|---|---|
| 2023-12-27 → 2024-03-28 | `{'m': 1.5, 'n_dias': 7}` | -0.34 |
| 2024-04-01 → 2024-06-28 | `{'m': 1.5, 'n_dias': 7}` | -0.42 |
| 2024-07-01 → 2024-09-25 | `{'m': 1.5, 'n_dias': 7}` | -0.93 |
| 2024-09-26 → 2024-12-27 | `{'m': 1.5, 'n_dias': 7}` | -0.83 |
| 2024-12-30 → 2025-04-01 | `{'m': 2.0, 'n_dias': 7}` | -0.9 |
| 2025-04-02 → 2025-07-03 | `{'m': 2.0, 'n_dias': 7}` | -0.87 |
| 2025-07-04 → 2025-09-30 | `{'m': 2.0, 'n_dias': 7}` | -0.91 |
| 2025-10-01 → 2025-12-15 | `{'m': 2.0, 'n_dias': 5}` | -0.79 |

## Grade completa (amostra de pesquisa inteira, só para ver robustez)

| Parâmetros | Sharpe | Trades | Max DD |
|---|---|---|---|
| `{'m': 1.5, 'n_dias': 5}` | -0.72 | 101 | -22.4% |
| `{'m': 1.5, 'n_dias': 7}` | -0.64 | 90 | -16.9% |
| `{'m': 2.0, 'n_dias': 5}` | -0.8 | 101 | -24.8% |
| `{'m': 2.0, 'n_dias': 7}` | -0.7 | 90 | -19.4% |

## Análise do validador
**Veredito final:** REJEITADA
**Concorda com o veredito automático?** Sim. Falham 5 de 7 critérios (Sharpe OOS −0,94, DSR 3,1%, anos, grade, custos 2x). As 4 combinações da grade são negativas na amostra de pesquisa inteira (Sharpe −0,64 a −0,80) e o walk-forward escolheu parâmetros com Sharpe de treino negativo em **todas** as 8 janelas (−0,34 a −0,93): não havia combinação lucrativa para escolher.

Conferência do código: implementa a hipótese fielmente. `max10/min10` e `min5/max5` usam `close(t−1…t−10)` (o fechamento de t não entra), ATR(14) de Wilder com `ewm(alpha=1/14)`, `frac = min(1; 0,02·close/stop)` fixado no gatilho e mantido, janela de N barras com `posição(t−1)=0`, saída por canal de 5, bloqueio por `t + BDay(1)` sem olhar o índice futuro, aquecimento de 30. O motor aplica stop/alvo da barra do sinal (`shift(1)`) a partir da abertura de entrada. Sem look-ahead: high/low de t só entram no ATR, usado na abertura de t+1.

Números do backtest (m=1,5, N=7, 998 pregões, sem holdout):
- **Amostra inteira**: 90 trades, P&L −R$ 9.719, **bruto −R$ 999** (custos R$ 8.721, fora o CDI). Saídas: sinal/tempo 56 (média −R$ 119), stop 20 (−R$ 2.198), alvo 14 (+R$ 2.923), `stop_both` 0. Alvos entre resolvidos: **41,2%** (14/34), acima da geometria neutra (34%), mas **abaixo do p* de 41,9% (44% com CDI)**. A deriva das saídas por sinal/tempo é levemente contra (−0,2% do nocional por trade).
- **OOS (walk-forward)**: 44 trades, P&L −R$ 8.855, **bruto −R$ 4.546**, custos R$ 4.309. Saídas: sinal/tempo 30 (média **+R$ 358**), stop 12 (−R$ 2.192), alvo **2** (+R$ 3.353). Só 14% dos resolvidos chegam ao alvo, bem abaixo dos 34% neutros: no OOS, os rompimentos que andaram foram cortados pelo tempo antes do alvo e os que falharam foram ao stop. Sharpe OOS sem custo nenhum: −0,69. A estratégia perde antes dos custos.
- **Por lado (OOS)**: compra 22 trades, −R$ 7.662; venda 22, −R$ 1.192, ambos com 41% de acerto. Na amostra inteira: compra 50 (−R$ 2.449), venda 40 (−R$ 7.270).
- **Por ano (amostra inteira)**: 2022 −R$ 2.051; 2023 +R$ 1.195; 2024 **−R$ 10.335**; 2025 +R$ 1.471. Nenhum ano compensa os custos com folga; 2024 (lateral/queda, como a hipótese temia) destrói o resultado.
- **Concentração**: o resultado já é negativo; sem os 5 maiores ganhos, a amostra inteira vai a −R$ 24.896 e sem os 10 a −R$ 39.276 (OOS: −R$ 26.079 e −R$ 35.542). Os ganhos são todos de ~R$ 3 mil (o alvo trava a cauda), sem um trade que carregue o resto.
- **Risco**: perda típica no stop ~R$ 2,2 mil (2,2% do capital), conforme o projetado. 4 das 5 piores perdas ficaram entre R$ 2,7 mil e R$ 3,3 mil (1,3 a 1,6× o stop projetado, gaps). Maior sequência: 4 perdas, −R$ 6.178. Pior dia −R$ 2.854 (03/10/2022, gap da eleição). **Drawdown de R$ 17,6 mil (−17%) iniciado em 08/09/2023 e não recuperado até 15/12/2025** (mais de 2 anos debaixo d'água).
- **Estabilidade de parâmetros**: N = 7 em 7 das 8 janelas; m = 1,5 nas 4 primeiras e 2,0 nas 4 últimas. Estável só no sentido de "menos ruim".

Comparação no mesmo dataset (amostra inteira, parâmetros padrão):
| Estratégia | Sharpe | Trades | Bruto | Líquido | Sharpe OOS |
|---|---|---|---|---|---|
| 021 rompimento 10d | −0,64 | 90 | −R$ 999 | −R$ 9.719 | −0,94 (44 trades) |
| 020 recuo 50d | −0,81 | 72 | −R$ 6.741 | −R$ 18.282 | −1,24 (45 trades) |
| `ma_cross` (baseline) | −0,14 | 7 | +R$ 20.844 | +R$ 19.763 | −0,90 (4 trades) |

A 021 melhora a 020 no bruto (de −R$ 6,7 mil para −R$ 1,0 mil), mas não fica positiva: a "continuação" que a 020 sugeria era basicamente ruído; seguir o rompimento dá ~zero antes dos custos, não um ganho. O baseline também é negativo no OOS, mas com 4 trades não serve de régua; a 021 não o supera de forma relevante (−0,94 contra −0,90).

Diagnóstico extra: sem bracket (só o sinal com tempo e canal), a amostra inteira tem bruto +R$ 2.184 e líquido −R$ 6.530; **a ponta comprada sem bracket dá +R$ 5.011 líquido (50 trades)** e a vendida −R$ 11.541, com o pior ano em 2022 (vendas contra a alta da eleição). É a única pista de vantagem, mas com ~22 trades OOS, não passa no mínimo de 30, e foi achada olhando o resultado (conta como tentativa).

### Pontos fortes
- Código limpo e fiel à hipótese, sem look-ahead; risco por trade controlado (~2,2% no stop), `stop_both` zero, perdas por gap limitadas a 1,6× o stop.
- Melhor que a 020 no bruto e no OOS; a fração de alvos entre resolvidos na amostra inteira (41%) ficou acima da geometria neutra (34%).

### Pontos fracos e riscos
- Bruto ≈ 0 na amostra inteira e negativo no OOS: não há vantagem a preservar. Os custos (0,15% por ida e volta mais CDI) comem tudo.
- No OOS, só 2 alvos em 44 trades; o alvo de 1,5 a 2 stops em 5 a 7 pregões é longe demais para o movimento do BBAS3 depois de um rompimento de 10 dias.
- Ponta vendida negativa na amostra inteira; o requisito de 30 trades OOS obriga a operar a ponta que perde.
- Drawdown de mais de 2 anos sem recuperar: inviável para capital próprio.
- O efeito de curto prazo no BBAS3 parece nulo nos dois sentidos (020 fade e 021 rompimento), coerente com o item 1 do "Por que pode falhar".

### O que testar a seguir (sugestões concretas para o estrategista)
1. **Parar de buscar direção de 3 a 10 dias no BBAS3 D1 sozinho**: duas famílias opostas deram bruto ≤ 0. A próxima iteração deve mudar de horizonte ou de informação, não de bracket.
2. **Horizonte mais longo (momentum de 3 a 12 meses ou tendência de 50/200 dias) em vários ativos** (cesta de bancos/blue chips: BBAS3, ITUB4, BBDC4, PETR4, VALE3...) para ter ≥30 trades OOS sem depender de um ativo. Isso exige auditar os novos datasets antes.
3. Se insistir no BBAS3 D1: **só compra, sem alvo fixo** (stop de 1,5 a 2 ATR mais saída por canal/tempo), já que a ponta comprada sem bracket é a única positiva; mas isso precisa de outro gatilho de frequência ou de um painel de ativos para chegar a 30 trades OOS, e soma tentativas ao dataset (já são 10, DSR fica mais exigente).
4. Filtro de regime (IBOV acima da MM200 ou inclinação da MM50 do próprio ativo) só depois de auditar o IBOV D1; o pior ano (2024) e o pior lado (vendas de 2022) são problemas de regime.
