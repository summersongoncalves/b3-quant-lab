# falso_rompimento_diario_10d em BBAS3_D1

**Veredito automático: REJECTED**  
Swing: false breakout of the 10-day extreme (Turtle Soup / +1), stop behind the wick with ATR floor, target m*stop, risk-sized, structure and time exits · swing · gerado em 2026-12-18T23:52:39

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
| P&L total / custos | R$ -7,366.88 / R$ 5,532.23 |
| Retorno anual acima do CDI | -7.1% |
| Sharpe / Sortino | -0.87 / -0.79 |
| Deflated Sharpe (14 tentativas no dataset) | 1.7% |
| Max drawdown | -9.4% |
| Trades / acerto / payoff | 51 / 39% / 1.24 |
| Profit factor | 0.80 |
| Exposição | 34% das barras |
| Custos / lucro bruto | 302% |
| Sharpe com custos 2x | -1.21 |

Sharpe por ano: 2023: 0.0, 2024: -0.66, 2025: -1.08

![equity](equity.png)

## Parâmetros escolhidos em cada janela

| Teste | Parâmetros | Sharpe no treino |
|---|---|---|
| 2023-12-27 → 2024-03-28 | `{'m': 1.0, 'n_dias': 5}` | 0.53 |
| 2024-04-01 → 2024-06-28 | `{'m': 1.0, 'n_dias': 5}` | 0.34 |
| 2024-07-01 → 2024-09-25 | `{'m': 1.0, 'n_dias': 5}` | 0.34 |
| 2024-09-26 → 2024-12-27 | `{'m': 1.0, 'n_dias': 5}` | 0.07 |
| 2024-12-30 → 2025-04-01 | `{'m': 1.0, 'n_dias': 5}` | -0.26 |
| 2025-04-02 → 2025-07-03 | `{'m': 1.0, 'n_dias': 5}` | -0.44 |
| 2025-07-04 → 2025-09-30 | `{'m': 1.0, 'n_dias': 5}` | -0.33 |
| 2025-10-01 → 2025-12-15 | `{'m': 1.0, 'n_dias': 7}` | -0.85 |

## Grade completa (amostra de pesquisa inteira, só para ver robustez)

| Parâmetros | Sharpe | Trades | Max DD |
|---|---|---|---|
| `{'m': 1.0, 'n_dias': 5}` | -0.16 | 99 | -8.9% |
| `{'m': 1.0, 'n_dias': 7}` | -0.22 | 88 | -12.4% |
| `{'m': 1.5, 'n_dias': 5}` | -0.51 | 99 | -17.1% |
| `{'m': 1.5, 'n_dias': 7}` | -0.39 | 88 | -20.6% |

## Análise do validador
**Veredito final:** REJEITADA
**Concorda com o veredito automático?** Sim. Falham 5 de 7 critérios (Sharpe OOS −0,87, DSR 1,7%, anos, grade, custos 2x). Ao contrário da 020/021, aqui existe bruto positivo na amostra inteira (+R$ 13,3 mil com m=1, N=7), mas ele vem quase todo de 2022 (+R$ 14,0 mil). De 2023 a 2025 o bruto soma −R$ 0,7 mil, e no trecho OOS ele é ~zero (−R$ 1,8 mil no walk-forward; +R$ 0,3 mil no backtest completo), contra R$ 5,5 mil de custos (302% do bruto).

Conferência do código: implementa a hipótese (gatilhos A e B, `ext` = mín/máx de t e t−1, stop = máx(estrutura + 0,25 ATR; 1,25 ATR), alvo m×stop, `frac` para 2% de risco, janela de N barras, saída por fechamento além do pavio, bloqueio por `t + BDay(1)`, aquecimento de 30). Não achei look-ahead: `minD/maxD` usam `shift(1)`, e high/low de t só decidem a abertura de t+1. Divergência menor: se compra e venda disparassem no mesmo dia, o código abriria a venda (o `short_trig` é filtrado contra o `long_trig` já zerado), e a hipótese pede "sem trade". Isso aconteceu em 0 dias da amostra, então não altera nada.

Números do backtest completo (998 pregões, 20/12/2021 a 15/12/2025, sem holdout):

| | m=1, N=7 (padrão) | m=1, N=5 (escolha do WF) |
|---|---|---|
| Trades / líquido | 88 / +R$ 3.590 | 99 / +R$ 5.938 |
| Bruto / custos (sem CDI) | +13.291 / 9.701 | +16.862 / 10.924 |
| Sharpe (acima do CDI) / DD | −0,22 / −12,4% | −0,16 / −8,9% |
| Sem os 5 maiores | −R$ 10.188 | −R$ 7.965 |
| Sem os 10 maiores | −R$ 19.742 | −R$ 17.477 |
| Trecho OOS (desde 27/12/2023) | 45 trades, −R$ 4.615 (bruto +255) | 51 trades, −R$ 7.622 (bruto −2.073) |

Os 5 maiores trades são alvos normais (R$ 1,9 mil a R$ 3,8 mil), e não caudas. Mesmo assim, tirar 5 de 88 já zera e inverte o resultado: a margem é de ~R$ 40 por trade.

Bruto por ano (m=1, N=7): 2022 +14.009 | 2023 −973 | 2024 −2.978 | 2025 +3.233. Com N=5: +13.529 | +5.406 | +1.170 | −3.243. Em toda a grade, 2022 sozinho tem bruto maior que o total. Depois de 2022 o sinal some, e o sinal do bruto por ano troca conforme N (2023 e 2025 invertem entre N=5 e N=7). Isso é ruído.

Por ano e lado (m=1, N=7; n, R$, acerto):

| Ano | Compra | Venda |
|---|---|---|
| 2022 | 7, +5.537, 71% | 11, +6.541, 64% |
| 2023 | 7, −1.111, 57% | 18, −2.761, 44% |
| 2024 | 12, −6.670, 33% | 8, +1.166, 50% |
| 2025 | 12, +1.090, 58% | 13, −200, 38% |

Por lado: venda +R$ 4,7 mil (50 trades) e compra −R$ 1,2 mil (38) com N=7. Com N=5 inverte: compra +R$ 5,2 mil e venda +R$ 0,8 mil. Nenhum lado é consistente. No OOS (N=7), venda +R$ 966 (21) e compra −R$ 5.581 (24).

Saídas (m=1, N=7): alvo 32 (média +R$ 2.002), stop 16 (−R$ 2.105), sinal 40, sendo 28 por estrutura/bloqueio (média −R$ 946) e 12 por tempo (−R$ 25). `stop_both`: 0.
- "Alvo entre resolvidos" dá 66,7% (32/48), bem acima do p* de 52,7%, mas o número **engana**: a saída por estrutura tira justamente os perdedores antes do stop. Contando as saídas por estrutura como perdas parciais, o alvo sai em 32 de 76 trades decididos (42%), com payoff de 2.002 contra perda média de 1.367. O equilíbrio é 40,6% antes dos custos e ~43 a 44% com custos e CDI. A folga real é de 1 a 2 pp, dentro do erro.
- O previsto na hipótese (perdedores menores que um stop cheio) se confirmou. Só que a saída por estrutura transforma muitos trades que talvez voltassem em perdas de ~0,45 stop.
- Maior perda: −R$ 2.267 (2,3%, 19/05/2022), perto do projetado (2,0% + custos). As outras 4 piores ficam em ~R$ 2.120 a 2.150. Sem gaps além do stop relevantes.

Risco para capital limitado (m=1, N=7, R$ 100 mil): pior trade −2,3%; maior sequência de perdas de 5 trades, −R$ 7.314 (7,3%); pior dia −R$ 2.326. O drawdown de −R$ 14.166 vai do pico de 29/05/2023 ao vale de 20/06/2024 e **não se recupera até o fim da amostra** (2,5 anos debaixo d'água). No OOS do walk-forward, o DD é de −9,4%, com Sharpe de −0,66 em 2024 e −1,08 em 2025.

Estabilidade de parâmetros: o WF escolhe m=1, N=5 em 7 de 8 janelas (estável), mas o Sharpe de treino cai de 0,53 para −0,85 ao longo das janelas. A vantagem de 2022 sai da janela de treino e não é reposta. m=1,5 piora em tudo (bruto de 6,4 a 9,6 mil contra custos de ~10,9 a 9,7 mil).

Comparação no mesmo período (backtest completo, parâmetros padrão):

| | Sharpe amostra | Bruto | Líquido | Trecho OOS |
|---|---|---|---|---|
| 022 (m=1, N=7) | −0,22 | +13.291 | +3.590 | −4.615 (45 trades) |
| 021 (m=1,5, N=7) | −0,64 | −999 | −9.719 | −8.992 (43) |
| 020 (m=1,5, N=7) | −0,81 | −6.741 | −18.282 | −13.287 (40) |
| `ma_cross` (20/100) | −0,14 | +20.844 | +19.763 | −17.479 (4) |

A 022 é a menos ruim das três e a primeira com bruto positivo, mas o OOS continua negativo. Ela não bate o baseline na amostra (−0,22 contra −0,14). O baseline tem 7 trades e não serve de régua estatística.

**Estratégia invertida (só comentário, nada foi rodado no `validate`):** inverter troca stop e alvo (com m=1 a geometria é simétrica) e mantém os custos.
- **022**: invertida, a amostra inteira tem bruto −R$ 13,3 mil (perde antes dos custos, sobretudo em 2022). No OOS do WF, o bruto vira +R$ 1,8 mil contra R$ 5,5 mil de custos, ≈ −R$ 3,7 mil. Nenhuma chance.
- **020**: no OOS, o bruto invertido fica em +R$ 10,1 mil contra R$ 6,4 mil de custos (≈ +R$ 3,7 mil em 2 anos, abaixo do CDI sobre a exposição). Na amostra inteira, +R$ 6,7 mil contra R$ 11,5 mil de custos ≈ −R$ 4,8 mil, e o sinal por ano e lado oscila. Não tem chance consistente.
- **021**: no OOS, o bruto invertido fica em +R$ 4,5 mil contra R$ 4,3 mil de custos (≈ zero). Na amostra inteira, +R$ 1,0 mil contra R$ 8,7 mil ≈ −R$ 7,7 mil. Nenhuma chance.

Errar 60 a 70% das vezes não basta para inverter: o bruto negativo precisa ser bem maior que os custos, que se pagam nos dois sentidos, e precisa se repetir em vários anos. Nenhuma das três passa nisso.

### Pontos fortes
- Primeira hipótese do ciclo com bruto positivo na amostra inteira e em toda a grade (+R$ 6,4 mil a +R$ 16,9 mil), e a menos ruim no OOS (−R$ 7,4 mil contra −R$ 8,9 mil e −R$ 16,5 mil).
- O controle de risco funcionou como projetado: perda máxima de 2,3%, nenhum `stop_both`, perdedores por estrutura com ~0,45 stop e 51 trades OOS (frequência acima do previsto).
- O código é causal e fiel à hipótese, com um WF estável na escolha de parâmetros.

### Pontos fracos e riscos
- A vantagem vem de um único ano (2022, eleição e alta do papel). De 2023 a 2025, o bruto é ~zero e os custos (~R$ 110 por trade, mais o CDI) a tornam negativa.
- A margem por trade é mínima: sem os 5 maiores (alvos comuns), o resultado vira −R$ 8 a −10 mil.
- Lados e anos trocam de sinal conforme N (5 ou 7): não há padrão estável.
- O drawdown de 2023 a 2024 não se recuperou em 2,5 anos.
- O "acerto entre resolvidos" de 67% é um artefato da saída por estrutura. O equilíbrio real está a 1 a 2 pp.

### O que testar a seguir (sugestões concretas para o estrategista)
1. **Encerrar a busca de direção em 3 a 10 dias no BBAS3 D1 sozinho.** Três famílias (fade, momentum e falso rompimento) deram bruto ≤ 0 fora de 2022. O dataset já tem 14 tentativas, e cada nova reduz o DSR.
2. Se o falso rompimento continuar, testar num **painel de ações líquidas** (BBAS3, ITUB4, BBDC4, PETR4, VALE3...) com regra idêntica, para ter centenas de trades e separar a vantagem de 2022 do ruído. Antes, auditar os novos datasets D1 (regra 6).
3. Trocar de horizonte: o falso rompimento do extremo diário pode ter mais força **intradiário no dia seguinte** (M5/M15 na abertura de t+1). Lembrar que a 005 (Turtle Soup M5 em VBBR3) falhou: preferir futuros (WIN) com custo menor por trade.
4. Se insistir no D1: estudar a saída por estrutura (fechamento além do pavio) contra a saída só por stop **como estudo de evento descritivo**, sem P&L por lado, antes de virar hipótese. É a peça que mais custa (28 trades, −R$ 26 mil).
