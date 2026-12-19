# recuo_tendencia_50d em BBAS3_D1

**Veredito automático: REJECTED**  
Swing: pullback of 3 closes in the direction of the 50-day SMA slope, bracket ~1 ATR, time exit · swing · gerado em 2026-12-18T23:36:26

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
| P&L total / custos | R$ -16,546.30 / R$ 6,441.86 |
| Retorno anual acima do CDI | -12.0% |
| Sharpe / Sortino | -1.24 / -1.03 |
| Deflated Sharpe (6 tentativas no dataset) | 1.6% |
| Max drawdown | -20.5% |
| Trades / acerto / payoff | 45 / 36% / 1.20 |
| Profit factor | 0.66 |
| Exposição | 28% das barras |
| Custos / lucro bruto | 64% |
| Sharpe com custos 2x | -1.55 |

Sharpe por ano: 2023: 11.22, 2024: -0.43, 2025: -2.06

![equity](equity.png)

## Parâmetros escolhidos em cada janela

| Teste | Parâmetros | Sharpe no treino |
|---|---|---|
| 2023-12-27 → 2024-03-28 | `{'m': 1.5, 'n_dias': 7}` | -0.48 |
| 2024-04-01 → 2024-06-28 | `{'m': 1.5, 'n_dias': 7}` | 0.17 |
| 2024-07-01 → 2024-09-25 | `{'m': 1.5, 'n_dias': 5}` | -0.13 |
| 2024-09-26 → 2024-12-27 | `{'m': 2.0, 'n_dias': 5}` | -0.41 |
| 2024-12-30 → 2025-04-01 | `{'m': 1.5, 'n_dias': 7}` | 0.18 |
| 2025-04-02 → 2025-07-03 | `{'m': 1.5, 'n_dias': 5}` | -0.1 |
| 2025-07-04 → 2025-09-30 | `{'m': 1.5, 'n_dias': 7}` | -0.77 |
| 2025-10-01 → 2025-12-15 | `{'m': 1.5, 'n_dias': 5}` | -0.53 |

## Grade completa (amostra de pesquisa inteira, só para ver robustez)

| Parâmetros | Sharpe | Trades | Max DD |
|---|---|---|---|
| `{'m': 1.5, 'n_dias': 5}` | -0.93 | 91 | -22.4% |
| `{'m': 1.5, 'n_dias': 7}` | -0.81 | 72 | -18.3% |
| `{'m': 2.0, 'n_dias': 5}` | -1.27 | 91 | -39.0% |
| `{'m': 2.0, 'n_dias': 7}` | -1.06 | 72 | -29.8% |
| `{'m': 2.5, 'n_dias': 5}` | -1.34 | 91 | -43.8% |
| `{'m': 2.5, 'n_dias': 7}` | -1.06 | 72 | -31.0% |

## Análise do validador
**Veredito final:** REJEITADA
**Concorda com o veredito automático?** Sim. Falham 5 de 7 critérios, e o problema não é só o OOS: a estratégia perde **antes dos custos** na amostra de pesquisa inteira, em todas as 6 combinações da grade (Sharpe de −0,81 a −1,34). Não há vantagem a preservar.

Conferência do código: implementa a hipótese fielmente (SMA50 com inclinação de 20, recuo de 3 fechamentos, ATR(14) de Wilder, stop = min(1 ATR; 2% do close), alvo = m × stop, janela de N barras com `alvo(t−1)=0`, bloqueio por `t + BDay(1)`, aquecimento de 70). O motor usa a distância de stop/alvo da barra do sinal (`shift(1)`) a partir da abertura de entrada. Não achei look-ahead: o ATR usa high/low de t, mas só decide na abertura de t+1.

Números do backtest completo (m=1,5, N=7, 998 pregões, sem holdout):
- 72 trades, acerto de 37,5%. Entre os resolvidos, 35,5% chegam ao alvo (22 de 62), **abaixo da geometria neutra (39%)** e longe do p* de 43%. O recuo dá uma direção um pouco **pior** que o acaso.
- Saídas: stop 40 (56%), alvo 22 (31%), tempo 10 (14%), `stop_both` 0. A suposição do motor sobre stop e alvo no mesmo dia não pesa.
- Bruto de −R$ 6.741 e custos de R$ 11.541: os custos ampliam a perda, mas o bruto já é negativo.
- Sem os 5 maiores trades: −R$ 36.840. Sem os 10 maiores: −R$ 50.928.
- Maior perda por trade: −R$ 2.795 (2,8%, 13/03/2023, gap além do stop), perto do projetado (2,15% + gap). As outras 4 piores ficam em ~R$ 2.240, no stop teto mais custos. O risco de cauda ficou controlado, como a hipótese previa.
- Maior sequência de perdas: 6 trades, −R$ 12.195 (12% do capital). Pior dia: −R$ 2.575.
- Drawdown: −R$ 18.282 (−18%), com o vale em 09/12/2025, no fim da amostra. **Não houve recuperação**: a curva termina no fundo.

Por ano e lado (m=1,5, N=7):

| Ano | Compra (n, R$, acerto) | Venda (n, R$, acerto) | BBAS3 no ano |
|---|---|---|---|
| 2022 | 11, −5.025, 27% | 4, +1.171, 50% | +33% |
| 2023 | 13, +2.241, 46% | 4, −3.773, 25% | +82% |
| 2024 | 13, −5.578, 31% | 9, +7.213, 67% | −4% |
| 2025 | 9, −5.918, 33% | 9, −8.612, 22% | −5% |

- O temor da hipótese (treino dominado pela alta de 2023) é real, mas é pior do que isso: mesmo em 2023, com o papel subindo 82% e a média subindo em 91% dos dias, as compras no recuo renderam só +R$ 2,2 mil em 13 trades, e o ano fechou negativo. Em 2022, também de alta (+33%), as compras perderam R$ 5 mil com 27% de acerto.
- A única célula boa (vendas de 2024, +R$ 7,2 mil em 9 trades) é amostra minúscula e se inverte em 2025 (−R$ 8,6 mil). Por lado no total: compra −R$ 14,3 mil (46 trades) e venda −R$ 4,0 mil (26).
- No OOS: 40 trades e −R$ 12,9 mil no backtest completo. No walk-forward, 45 trades e −R$ 16,5 mil.

Estabilidade de parâmetros: o walk-forward escolhe m=1,5 em 7 de 8 janelas e alterna N entre 5 e 7. Mas o Sharpe de treino da escolha é negativo em 6 de 8 janelas: ele escolhe a combinação menos ruim, e não uma boa. A grade toda é negativa, e m maior piora (o alvo distante quase nunca é atingido).

Comparação com o baseline: `ma_cross` (padrão) dá Sharpe de −0,14 na pesquisa inteira (7 trades) e cerca de −R$ 17,5 mil no trecho OOS. A 020 perde R$ 16,5 mil no OOS do walk-forward e fica com Sharpe pior na amostra inteira (−0,81 contra −0,14). Não bate o baseline de forma significativa. As duas perdem para o CDI num BBAS3 lateral/em queda.

### Pontos fortes
- O controle de risco funcionou como projetado: a maior perda ficou em 2,8%, sem `stop_both`, e o bloqueio de resultado tirou o gap de 13% de maio/2025.
- O código está limpo, causal e fiel à hipótese. A frequência (45 trades OOS) e o custo/alvo ficaram como previstos.
- Com a hipótese pré-registrada e só 6 tentativas, a rejeição é informativa: o recuo de 3 fechamentos dentro da inclinação da MM50 **não** prevê os próximos 5 a 7 pregões do BBAS3.

### Pontos fracos e riscos
- Não há vantagem bruta em nenhum ano nem em nenhum lado de forma consistente. O acerto entre os resolvidos (35,5%) fica abaixo da geometria neutra (39%).
- O stop de ~0,9 ATR está dentro do ruído diário do BBAS3: 56% das saídas são stop, muitas em 1 a 3 pregões. O recuo de 3 dias tende a continuar (falha nº 2 da hipótese), e isso é coerente com o comportamento já visto em M5.
- A curva termina no vale do drawdown (−18%), sem recuperação em 4 anos. Para capital próprio, é inaceitável.
- O efeito de regime não é a explicação: o padrão falha também nos anos de tendência forte (2022 e 2023).

### O que testar a seguir (sugestões concretas para o estrategista)
1. **Trocar a família, não afinar parâmetros.** Mudar m e N não salva: a grade inteira é negativa e o bruto também. A iteração 2 não deve ser "020 com stop maior".
2. Se continuar no direcional, testar **entrada a favor do movimento** em vez de no recuo: rompimento da máxima/mínima de 20 dias (Donchian/turtle) ou fechamento novo extremo com a MM50 inclinada. Os dados sugerem que o recuo de curto prazo continua, e um rompimento captura isso em vez de lutar contra. Atenção: a frequência no BBAS3 D1 é o gargalo (precisa de ≥30 trades OOS). Conferir a contagem antes, como foi feito aqui.
3. Se mantiver o recuo, o stop precisa ficar **fora do ruído** (≥1,5 a 2 ATR) com o dimensionamento ajustado para o risco de 2% (posição parcial, `position` < 1). Hoje o teto de 2% força o stop para dentro do range de um dia. Testar só se o estrategista justificar com a geometria neutra, e não com estes resultados.
4. Considerar um filtro de regime de mercado (IBOV acima da MM200, ou o setor de bancos) em vez da tendência do próprio papel: a tendência de 50 dias do BBAS3 sozinha não carregou informação aqui.
5. Manter o bloqueio de resultado e o teto de risco por trade em qualquer versão. Eles funcionaram.
