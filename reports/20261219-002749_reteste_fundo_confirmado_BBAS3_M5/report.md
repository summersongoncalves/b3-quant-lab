# reteste_fundo_confirmado em BBAS3_M5

**Veredito automático: REJECTED**  
Long on a confirmed retest of a marked bottom (candle closes back above, lower volume), stop 0.3% below the bottom, target before the pullback peak · day trade · gerado em 2026-12-19T00:27:49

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
| Período | 2022-08-24 → 2026-01-19 (849 dias) |
| P&L total / custos | R$ -49,453.40 / R$ 47,689.66 |
| Retorno anual acima do CDI | -15.6% |
| Sharpe / Sortino | -3.09 / -3.47 |
| Deflated Sharpe (13 tentativas no dataset) | 0.0% |
| Max drawdown | -49.5% |
| Trades / acerto / payoff | 311 / 41% / 0.74 |
| Profit factor | 0.51 |
| Exposição | 7% das barras |
| Custos / lucro bruto | 2704% |
| Sharpe com custos 2x | -5.22 |

Sharpe por ano: 2022: -3.91, 2023: -3.36, 2024: -1.17, 2025: -4.16, 2026: -6.76

![equity](equity.png)

## Parâmetros escolhidos em cada janela

| Teste | Parâmetros | Sharpe no treino |
|---|---|---|
| 2022-08-24 → 2022-09-21 | `{'frac_alvo': 0.75, 'filtro_volume': True}` | -2.13 |
| 2022-09-22 → 2022-10-20 | `{'frac_alvo': 0.75, 'filtro_volume': True}` | -3.03 |
| 2022-10-21 → 2022-11-21 | `{'frac_alvo': 0.75, 'filtro_volume': True}` | -4.06 |
| 2022-11-22 → 2022-12-19 | `{'frac_alvo': 0.75, 'filtro_volume': True}` | -4.66 |
| 2022-12-20 → 2023-01-17 | `{'frac_alvo': 1.0, 'filtro_volume': True}` | -3.67 |
| 2023-01-18 → 2023-02-14 | `{'frac_alvo': 1.0, 'filtro_volume': True}` | -2.83 |
| 2023-02-15 → 2023-03-16 | `{'frac_alvo': 1.0, 'filtro_volume': True}` | -2.9 |
| 2023-03-17 → 2023-04-14 | `{'frac_alvo': 1.0, 'filtro_volume': True}` | -2.57 |
| 2023-04-17 → 2023-05-16 | `{'frac_alvo': 1.0, 'filtro_volume': True}` | -4.63 |
| 2023-05-17 → 2023-06-14 | `{'frac_alvo': 1.0, 'filtro_volume': True}` | -5.36 |
| 2023-06-15 → 2023-07-12 | `{'frac_alvo': 1.0, 'filtro_volume': True}` | -4.42 |
| 2023-07-13 → 2023-08-09 | `{'frac_alvo': 1.0, 'filtro_volume': True}` | -4.22 |
| 2023-08-10 → 2023-09-06 | `{'frac_alvo': 1.0, 'filtro_volume': True}` | -1.88 |
| 2023-09-08 → 2023-10-05 | `{'frac_alvo': 1.0, 'filtro_volume': True}` | -1.63 |
| 2023-10-06 → 2023-11-06 | `{'frac_alvo': 1.0, 'filtro_volume': True}` | -0.87 |
| 2023-11-07 → 2023-12-05 | `{'frac_alvo': 1.0, 'filtro_volume': True}` | -3.17 |
| 2023-12-06 → 2024-01-05 | `{'frac_alvo': 1.0, 'filtro_volume': True}` | -3.46 |
| 2024-01-08 → 2024-02-02 | `{'frac_alvo': 1.0, 'filtro_volume': True}` | -3.12 |
| 2024-02-05 → 2024-03-05 | `{'frac_alvo': 1.0, 'filtro_volume': True}` | -2.81 |
| 2024-03-06 → 2024-04-03 | `{'frac_alvo': 1.0, 'filtro_volume': True}` | -1.95 |
| 2024-04-04 → 2024-05-02 | `{'frac_alvo': 1.0, 'filtro_volume': True}` | -1.48 |
| 2024-05-03 → 2024-05-31 | `{'frac_alvo': 1.0, 'filtro_volume': True}` | -1.22 |
| 2024-06-03 → 2024-06-28 | `{'frac_alvo': 1.0, 'filtro_volume': True}` | -1.12 |
| 2024-07-01 → 2024-07-26 | `{'frac_alvo': 1.0, 'filtro_volume': True}` | -0.03 |
| 2024-07-29 → 2024-08-23 | `{'frac_alvo': 1.0, 'filtro_volume': True}` | -0.67 |
| 2024-08-26 → 2024-09-20 | `{'frac_alvo': 0.75, 'filtro_volume': True}` | -1.01 |
| 2024-09-23 → 2024-10-18 | `{'frac_alvo': 0.75, 'filtro_volume': True}` | -1.35 |
| 2024-10-21 → 2024-11-18 | `{'frac_alvo': 1.0, 'filtro_volume': True}` | -2.68 |
| 2024-11-19 → 2024-12-17 | `{'frac_alvo': 1.0, 'filtro_volume': True}` | -0.16 |
| 2024-12-18 → 2025-01-20 | `{'frac_alvo': 1.0, 'filtro_volume': True}` | -0.01 |
| 2025-01-21 → 2025-02-17 | `{'frac_alvo': 1.0, 'filtro_volume': True}` | -0.8 |
| 2025-02-18 → 2025-03-19 | `{'frac_alvo': 0.75, 'filtro_volume': True}` | 0.52 |
| 2025-03-20 → 2025-04-16 | `{'frac_alvo': 0.75, 'filtro_volume': False}` | -1.75 |
| 2025-04-17 → 2025-05-19 | `{'frac_alvo': 0.75, 'filtro_volume': True}` | -2.07 |
| 2025-05-20 → 2025-06-16 | `{'frac_alvo': 1.0, 'filtro_volume': True}` | -1.91 |
| 2025-06-17 → 2025-07-15 | `{'frac_alvo': 1.0, 'filtro_volume': True}` | -3.12 |
| 2025-07-16 → 2025-08-12 | `{'frac_alvo': 1.0, 'filtro_volume': True}` | -2.7 |
| 2025-08-13 → 2025-09-09 | `{'frac_alvo': 1.0, 'filtro_volume': True}` | -2.35 |
| 2025-09-10 → 2025-10-07 | `{'frac_alvo': 1.0, 'filtro_volume': False}` | -3.79 |
| 2025-10-08 → 2025-11-04 | `{'frac_alvo': 1.0, 'filtro_volume': False}` | -3.69 |
| 2025-11-05 → 2025-12-03 | `{'frac_alvo': 1.0, 'filtro_volume': True}` | -3.55 |
| 2025-12-04 → 2026-01-06 | `{'frac_alvo': 1.0, 'filtro_volume': True}` | -4.37 |
| 2026-01-07 → 2026-01-19 | `{'frac_alvo': 1.0, 'filtro_volume': True}` | -3.39 |

## Grade completa (amostra de pesquisa inteira, só para ver robustez)

| Parâmetros | Sharpe | Trades | Max DD |
|---|---|---|---|
| `{'frac_alvo': 0.75, 'filtro_volume': False}` | -4.08 | 522 | -85.6% |
| `{'frac_alvo': 0.75, 'filtro_volume': True}` | -3.04 | 294 | -49.3% |
| `{'frac_alvo': 1.0, 'filtro_volume': False}` | -3.7 | 582 | -86.7% |
| `{'frac_alvo': 1.0, 'filtro_volume': True}` | -2.73 | 330 | -50.5% |

## Análise do validador
**Veredito final:** REJEITADA
**Concorda com o veredito automático?** Sim. Falha em 5 dos 7 critérios, e a análise manual piora o quadro: o bruto é praticamente zero em todas as 4 combinações. A estratégia não tem vantagem nenhuma antes dos custos, e os custos (~R$ 150 por trade em R$ 100 mil) viram prejuízo integral.

### Conferência do código
- Implementa a hipótese: fundo 2+2 confirmado (o código o usa uma barra depois de j+2, o que é conservador), arma em 2× sd, nível morre em `L − sd`, `peak` reiniciado no toque, filtro `volume[i] < volume[j]`, alvo mínimo de 0,40%, sinal só até a barra n−3, stop e alvo medidos no close e aplicados pelo motor a partir da abertura seguinte.
- Sem look-ahead manual: `peak` usa até i−1, e o controle de posição usa low/high da barra i só no fechamento dela. Um simulador independente reproduziu os trades do motor (330/330, líquido de −50.165 contra −50.108).
- Detalhe sem efeito prático: ao criar o nível, o código não marca como toque as barras j+1..i−1 com `low = L + 0,01`.

### Números (amostra de pesquisa inteira, R$ 100 mil por trade)
| Combinação | Trades | Acerto | Aleatório (mesmo stop/alvo) | Bruto | Custos | Líquido | Max DD |
|---|---|---|---|---|---|---|---|
| frac 0,75 · sem filtro | 522 | 41,0% | 40,9% | −4.130 | 81.243 | −85.373 | −85,6% |
| frac 0,75 · filtro vol. | 294 | 41,8% | 40,3% | −2.560 | 46.378 | −48.939 | −49,3% |
| frac 1,0 · sem filtro | 582 | 39,5% | 37,3% | +3.495 | 90.095 | −86.600 | −86,7% |
| frac 1,0 · filtro vol. | 330 | 40,6% | 37,9% | +1.848 | 51.956 | −50.108 | −50,5% |

Walk-forward OOS: Sharpe −3,09, DSR 0,0%, 311 trades, acerto de 41%, payoff de 0,74, max DD de −49,5%. O bruto OOS foi de ~−1,8 mil contra 47,7 mil de custos (custos/bruto = 2704%).

### Critérios prévios da hipótese
- **Filtro de volume acerta mais que o controle?** Só por +0,8 a +1,1 pp (41,8 contra 41,0; 40,6 contra 39,5). Isso é ruído, e o líquido por trade não melhora (−152 contra −149 em frac 1,0). O ganho do filtro no total vem só de operar metade das vezes e pagar metade dos custos. **Na prática, falhou.**
- **Contra entrada aleatória com o mesmo stop/alvo:** +1,5 a +2,7 pp, cerca de 1 desvio-padrão das 20 sorteadas (dp de 2,2 a 3,0 pp). Não é significativo. A hipótese exigia pelo menos ~5 pp. A confirmação apagou o déficit de 3 a 5 pp do S2 limitado, mas não criou vantagem. **Falhou.**
- **Positivo sem os 20 maiores?** Não. O total já é negativo: −69.433 sem os 20 maiores (frac 1,0). **Falhou.**
- **Líquido por trade positivo em ≥3 de 4 anos?** 0 de 4. Todos os anos ficam entre −70 e −204 R$/trade. O "melhor" ano, 2024, é só o de menos trades. **Falhou.**
- **Acerto contra p*:** 40,6% contra p* de 52% (frac 1,0), e 41,8% contra 60% (frac 0,75). Faltam 12 e 18 pp.

### Saídas, risco e horário (frac 1,0 · filtro, a mais escolhida no WF)
- Saídas: stop 50%, alvo 29,7%, fechamento 20,3%, `stop_both` 0%. O resultado não depende da suposição do motor sobre a barra que toca stop e alvo.
- Perda no stop: mediana de −R$ 608 (0,61%), p5 de −777 e máxima de −899 (0,9%). A máxima fica uns 50% acima do projetado de ~590, por gaps/aberturas além do stop, mas isso é raro.
- Ganho no alvo: mediana de R$ 526. Saídas no fechamento: +R$ 7 em média.
- Maior sequência de perdas: 10 trades (−R$ 5,7 mil, 5,7% do capital). Pior dia: −R$ 1.759 (1,8%), em 2025-08-19. Máximo de 4 sinais num dia.
- O pico da curva é de +R$ 740, logo no começo. A curva nunca se recupera: o drawdown é praticamente a amostra inteira.
- **Última hora** (≤ 12 barras do fim): 39 sinais, acerto de 38,5%, −R$ 7.245, e 18 de 39 saem no fechamento. O resto: 291 sinais, acerto de 40,9%, −R$ 42.921. Tirar a última hora não salva nada.

### Comparações
- **Baseline ORB** (default, BBAS3 M5, mesma amostra): Sharpe −1,84, 707 trades, −R$ 73,8 mil. As duas perdem. A 023 tem Sharpe pior (−2,73 contra −1,84) e perde menos em R$ só porque opera menos.
- **S2 original** (estudo de 17/12, BBAS3, limitada no fundo com alvo no topo): 564 ops, acerto de 36%, −0,098% líquido por op., com custo de estudo de ~0,08%, ou seja, bruto de ~−0,02%/op. A 023 tem bruto de ~+0,006%/op e líquido de ~−0,15%/op com o custo cheio do motor. O bruto melhorou ~2 bps/op, nada perto dos ~15 bps que pagariam os custos.
- **Versão invertida** (vender na confirmação): não tem chance. O bruto da comprada é ~0 (entre −4 mil e +3,5 mil), então a vendida teria bruto ~0 e os mesmos 46 a 90 mil de custos.

### Pontos fortes
- Implementação limpa e causal, batendo trade a trade com um simulador independente. Sem dependência de `stop_both`.
- A confirmação por fechamento eliminou a seleção adversa da limitada: o acerto subiu do déficit de 3 a 5 pp contra o aleatório para cerca do aleatório.
- Risco por trade controlado e próximo do projetado (mediana de 0,61%).

### Pontos fracos e riscos
- **Não há sinal**: bruto ≈ 0 em todas as combinações e acerto igual ao aleatório. O volume de Wyckoff não separa os toques que seguram.
- A geometria é inviável com custos: stop de 0,45% contra alvo de 0,53 a 0,68% exige acerto de 52 a 60%, e o padrão entrega 40%.
- Custo cheio de ~0,14% por ida e volta contra movimentos de 0,5 a 0,7% de BBAS3 em M5: os custos comem ~25% do alvo antes de qualquer edge.
- Sequências de 10 stops seguidos e uma curva que nunca volta ao pico: para capital próprio, é o pior cenário.

### O que testar a seguir (sugestões concretas para o estrategista)
1. **Considerar a família "reteste do fundo" em BBAS3 M5 esgotada.** São ~12 variantes (S2 rodadas 1 e 2 mais a 023), todas com bruto ≤ 0 e acerto ≤ aleatório. Mais uma variação do gatilho (outro filtro de volume, VWAP, candle) é quase certamente mais uma tentativa no DSR sem chance. Se o ciclo continuar dentro do alvo, a mudança precisa ser estrutural, não um filtro novo.
2. **Se for insistir dentro do alvo**, o único eixo com alguma lógica é o **contexto**, e não o gatilho: só operar o reteste quando o dia está em tendência de alta. Por exemplo: preço acima da abertura do dia e da VWAP, e o fundo marcado mais alto que o fundo anterior do dia (fundo ascendente). A hipótese é que o suporte só segura a favor da tendência intradiária. Critério prévio: acerto ≥ aleatório + 5 pp com n ≥ 150. Verificar antes, de forma descritiva, se sobram trades suficientes.
3. **Atacar o custo com o horizonte**: um timeframe maior (M15/M30) dá alvos de ~1% com o mesmo custo absoluto, e o p* cai uns 5 a 8 pp. O alvo do usuário fixa M5, então isso exige pedir a ele que mude o alvo do ciclo.
4. Não perder tempo com a versão invertida nem com a remoção da última hora: nenhuma das duas muda o sinal.
