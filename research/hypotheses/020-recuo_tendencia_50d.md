# 020 · Recuo de 3 pregões a favor da tendência de 50 dias no BBAS3: comprar a fraqueza na alta e vender a força na baixa, com bracket de ~1 ATR e saída em até 7 pregões
- Dataset: BBAS3 D1
- Modo: swing
- Estilo: direcional
- Estado: REJEITADA

## Padrão
Quando a média de 50 pregões do BBAS3 sobe em relação a um mês atrás, um fechamento abaixo dos três fechamentos anteriores é um recuo dentro da tendência, e não uma reversão. Nos 5 a 7 pregões seguintes o preço tende a retomar a direção da tendência e chegar a 1,5 stop antes de chegar ao stop com mais frequência do que a geometria neutra (~39% entre os resolvidos). O caso da tendência de baixa é o espelho.

É a primeira hipótese de swing do laboratório. Ela não repete nenhuma família já testada no BBAS3. A única hipótese anterior nesse ativo (002) era momentum intradiário em M5 e morreu pelo custo, que comia 75% do bruto. Aqui o movimento esperado (~3% por trade) é ~20 vezes o custo de ida e volta. A 017 (RSI(2) diário) usava extremos diários contra o movimento e no WDO intradiário. Aqui o lado vem da tendência de 50 dias, e o recuo é só o ponto de entrada.

## Regras
Barras D1, ajustadas por proventos. Tudo é calculado no fechamento do dia t, com dados até t. A execução é na abertura de t+1, pela convenção do motor.

Indicadores:
- `sma50` = média simples de 50 fechamentos.
- `tend(t)` = +1 se `sma50(t) > sma50(t−20)`; −1 se `sma50(t) < sma50(t−20)`; 0 caso contrário.
- `atr` = ATR(14) de Wilder: true range = max(high − low, |high − close(t−1)|, |low − close(t−1)|), `ewm(alpha=1/14, adjust=False)`.
- Aquecimento: os 70 primeiros pregões do dataset não operam (50 da média + 20 da inclinação).

Gatilho no fechamento de t:
- **Compra** (`lado = +1`): `tend(t) = +1` e `close(t) < min(close(t−1), close(t−2), close(t−3))`.
- **Venda** (`lado = −1`): `tend(t) = −1` e `close(t) > max(close(t−1), close(t−2), close(t−3))`.

Janela de resultado trimestral (calendário, causal):
- `bloq(t)` = verdadeiro se `t + BDay(1)` (próximo dia útil pelo calendário de segunda a sexta, sem feriados, para não olhar o índice futuro) cai entre os dias **1 e 15 de fevereiro, maio, agosto ou novembro**. É quando o BB costuma divulgar o resultado: 4 dos 7 maiores gaps da amostra são dias seguintes a um resultado.
- Com `bloq(t)`, a posição alvo é 0. Isso fecha qualquer posição aberta na abertura do primeiro pregão da janela e impede entradas dentro dela. A primeira entrada possível sai do sinal do último dia da janela, executado na abertura do dia seguinte, depois do gap.

Posição alvo (máquina de estados, uma posição por vez):
- Se a posição alvo de t−1 é 0, há gatilho em t e `bloq(t)` é falso, abre-se uma **janela de N barras**: a posição alvo é `lado` de t até t+N−1, inclusive. O motor entra na abertura de t+1 e, se nada bater, sai na abertura de t+N, depois de N pregões carregados.
- A janela acaba antes se `bloq` ficar verdadeiro (posição alvo 0 a partir desse dia).
- Gatilhos dentro da janela são ignorados. A janela não encurta se a tendência virar.
- Depois de uma saída por stop ou alvo, a posição alvo continua em `lado` até o fim da janela, para o motor não reentrar. Depois da janela, é preciso pelo menos uma barra com posição alvo 0 (a regra "alvo de t−1 = 0" garante isso) e um gatilho novo.
- Não há saída por sinal além da janela e do `bloq`. A saída por tempo é o fim da janela.

## Risco e saída
Números da amostra de pesquisa (998 pregões, sem holdout, sem P&L): ATR(14) mediano de **2,17% do preço** (p10 1,56%; p90 3,16%), **R$ 0,44** por ação, com preço mediano de R$ 21,20. Último fechamento da pesquisa: ~R$ 22,00.

- **Stop loss**: `stop(t) = min(1,0 × atr(t); 0,02 × close(t))`, em R$ por ação, a partir do preço de entrada, fixo. O teto de 2% existe para cumprir o limite de risco por trade com posição cheia, já que o motor não dimensiona por volatilidade. Ele age em 62% dos dias. A mediana fica em **2,0% do preço (~0,92 ATR; p10 0,63 ATR)**, cerca de **R$ 0,44 por ação a R$ 22** e **R$ 2.000 numa posição de R$ 100 mil** (~4.545 ações).
- **Stop gain**: `alvo = m × stop`, com `m` = 1,5 (padrão): **3,0% (~1,4 ATR), R$ 0,66 por ação, R$ 3.000 por R$ 100 mil**. Na grade, `m` = 2,0 dá 4,0% (~1,85 ATR) e `m` = 2,5 dá 5,0% (~2,3 ATR).
- **Mesmo dia (`stop_both`)**: o range diário passa de 2,5 × stop (o mínimo para tocar os dois lados com `m` = 1,5) em só ~2,9% dos dias. É um efeito pequeno.
- **Saída por tempo**: N = 7 pregões (padrão; na grade 5 e 7).
- **Custo de ida e volta (C)**: taxas de swing de 2 × 0,030% mais 1 tick de slippage por lado (2 × R$ 0,01 / R$ 21,2 ≈ 0,094%) dá **C ≈ 0,154%**, R$ 0,034 por ação e **R$ 154 por R$ 100 mil**. Fora do C, o motor cobra o CDI (14% a.a.) sobre os dias investidos, ~0,052% por dia. Com a duração típica de ~4 a 5 pregões, isso soma ~0,23% e leva o custo efetivo para ~0,39%.
  - **Alvo/C**: ~19× com `m` = 1,5, 26× com 2,0 e 32× com 2,5. Com o CDI incluído, ~8×, 10× e 13×. Todos acima de 5×.
- **Acerto de equilíbrio** `p* = (S + C)/(T + S)`, com C = 0,154% (entre parênteses, com o CDI de ~0,23% somado ao custo):
  - `m` = 1,5: (2,0 + 0,154)/5,0 = **43%** (47%);
  - `m` = 2,0: 2,154/6,0 = **36%** (40%);
  - `m` = 2,5: 2,154/7,0 = **31%** (34%).
- **Geometria neutra** (os dois lados, de todos os dias, entrada na abertura seguinte, stop primeiro no mesmo dia, sem o lado do sinal):

  | N | m | alvo | stop | tempo | alvo entre resolvidos |
  |---|---|---|---|---|---|
  | 5 | 1,5 | 31% | 50% | 19% | 38% |
  | 5 | 2,0 | 20% | 52% | 28% | 28% |
  | 5 | 2,5 | 14% | 52% | 34% | 21% |
  | 7 | 1,5 | 35% | 54% | 11% | 39% |
  | 7 | 2,0 | 25% | 57% | 17% | 30% |
  | 7 | 2,5 | 19% | 58% | 23% | 25% |

  O padrão (N = 7, `m` = 1,5) é a combinação que exige a menor vantagem sobre a geometria neutra: ~4 pontos percentuais entre os resolvidos (39% → 43%). As outras exigem de 5 a 10.
- **Taxa de acerto esperada**: ~45 a 48% entre os resolvidos no padrão. Os argumentos:
  1. **Momentum de séries temporais.** A tendência de 1 a 3 meses tende a continuar na escala de dias a semanas (Moskowitz, Ooi & Pedersen, 2012). Em ação brasileira grande e líquida, o efeito é plausível, mas não é garantido.
  2. **Recuo como ponto de entrada.** O recuo curto dentro da tendência longa tende a ser comprado (Connors & Alvarez; Connors & Raschke, *Street Smarts*; de memória). O recuo dá entrada mais barata e o stop fica perto de onde a tendência começaria a falhar.
  3. **Fluxo.** No BBAS3, o fluxo de dividendos e de fundos de valor (*yield*) costuma comprar as quedas quando a tendência é de alta. Isso é conjectura e não foi medido.

  Se o acerto ficar perto de 39%, a tendência de 50 dias não dá direção aos próximos 7 pregões do BBAS3, e o recuo é só ruído.
- **Perda máxima por trade, custos incluídos**: no teto do stop, 2,0% + 0,154% ≈ **2,15%, R$ 2.154 por R$ 100 mil** (fica pouco acima dos ~2% da regra, por causa dos custos). Com o ATR abaixo de 2%, a perda é menor. Num **gap de 2× o stop**, ~4,15%, **R$ 4.150**.
  - Na geometria neutra, ~2,3 a 2,8% dos trades saem por gap além do stop. Esse número inclui os dias de resultado, que a janela de bloqueio exclui.
  - O maior gap da amostra (13,1%, 16/05/2025, resultado) cai fora das posições: o bloqueio zera em 01/05, e a entrada só pode acontecer na abertura de 16/05, já depois do gap.
  - O pior gap fora da janela foi o da eleição (6,6% em 03/10/2022, e 5,5% em 31/10/2022), que fica no treino.
- **Frequência esperada**: contagem só descritiva do gatilho com a máquina de estados e o bloqueio. Ela supõe que cada janela dura N barras (stops e alvos não liberam reentrada antes).
  - Com **N = 7**: 72 entradas na pesquisa (~1,5 por mês) e **~40 no trecho fora da amostra do walk-forward** (494 pregões a partir de 27/12/2023), sendo 22 compras e 18 vendas.
  - Com N = 5: 91 entradas, **~49 OOS**.
  - Todas as combinações da grade passam de 30 OOS. N = 10 daria só 33, sem folga, e por isso ficou fora.
  - Exposição: ~45 a 49% dos pregões.
  - **Fração esperada que chega ao alvo**: ~38 a 40% dos trades no padrão (contra 35% na geometria neutra), ~50% no stop e ~10% na saída por tempo.
- **Vendas**: ~45% dos trades OOS são vendidos. O aluguel do BBAS3 costuma ficar entre 0,5% e 2% a.a. Em 5 a 7 pregões, isso dá **~0,01% a 0,06% por trade**, menos de 2% do alvo, e não muda a conclusão. O motor já cobra o CDI também sobre a posição vendida, o que é conservador. Se o aluguel disparar (evento político), a ponta vendida fica mais cara do que o modelado.

## Parâmetros
| nome | padrão | grade |
|---|---|---|
| `m` (alvo em múltiplos do stop) | 1,5 | 1,5 · 2,0 · 2,5 |
| `n_dias` (saída por tempo, pregões) | 7 | 5 · 7 |

Ficam fixos, com valores padrão e sem otimização: `sma50` com inclinação de 20 pregões, recuo de 3 fechamentos, ATR(14), stop de 1,0 ATR com teto de 2% e janela de bloqueio dos dias 1 a 15. Isso dá 3 parâmetros contando o stop e uma grade de **6 combinações**.

## Por que pode falhar
1. **Regime.** A pesquisa tem dois regimes. Em 2023 houve uma alta quase contínua (a média subiu em 91% dos dias), e o OOS (2024–2025) teve lateralidade e queda, com o choque de maio de 2025. É possível que o lucro do treino venha da alta de 2023 e que, no OOS, os recuos virem reversões. O lado vendido de 2025 depende de notícias políticas e de crédito do agro, que andam aos saltos. O validador deve olhar o resultado por ano e por lado.
2. **O recuo de 3 dias pode ser continuação, e não pausa.** O BBAS3 já mostrou em M5 que o movimento de curto prazo continua mais do que reverte em alguns trechos. Se isso valer em D1, comprar o 3º dia de queda é comprar o início da perna seguinte, e a taxa de stop sobe acima dos ~50% neutros. Também é preciso checar se o resultado sobrevive sem os 5 e os 10 maiores trades.
3. **O bloqueio é aproximado e o risco político não tem calendário.** As datas de resultado entre os dias 1 e 15 são um padrão histórico, e não a agenda oficial de cada trimestre: se um resultado sair no dia 16 ou depois, a posição carrega o gap. Interferência do governo, troca de diretoria, anúncio de crédito direcionado e as eleições (2022 está no treino, 2026 não está na pesquisa) não podem ser bloqueados de forma causal. Um único gap de 6% contra custa ~3 stops.

## Por que é conservadora
Toda posição nasce com stop de no máximo ~2% do preço e alvo de 1,5 stop, dura no máximo 7 pregões e é sempre do lado da tendência de 50 dias, sem preço médio e sem pirâmide. A estratégia sai de mercado antes de cada janela de resultado, que concentra os maiores gaps do BBAS3, e o custo de ida e volta é menos de 1/19 do alvo. Um gestor de risco vê uma perda típica de ~R$ 2,2 mil por R$ 100 mil, um evento de cauda (gap de 2× stop) de ~R$ 4,2 mil e nenhum trade carregado no evento binário mais conhecido do ativo.

## Origem
- **Fontes**: pullback em tendência de Connors & Raschke (*Street Smarts*, 1995) e Elder (*Triple Screen*): tendência no prazo maior e entrada no recuo do prazo menor. A tendência é a inclinação da MM50 (momentum de séries temporais, Moskowitz, Ooi & Pedersen, 2012). O recuo de 3 fechamentos adapta a regra de "quedas seguidas" de Connors & Alvarez. Tudo citado de memória.
- **Variação ou refinamento**: nenhum. É a primeira hipótese de swing e a primeira em BBAS3 D1.
- **O que olhei nos dados** (`research/scratch/swing_bbas3_desc.py`, `swing_bbas3_freq.py`, `swing_bbas3_freq2.py`, `swing_bbas3_geom.py`; só `store.load("BBAS3", "D1")`, sem holdout e sem P&L nem retorno condicionado ao lado):
  - ATR(14) em R$ e em %, preço por trimestre e distribuição de gaps de abertura: mediana de |gap| de 0,27%, p99 de 3,2%, 6 gaps acima de 1,5 ATR e os 7 maiores com datas.
  - Fração de dias em tendência por ano.
  - Frequência do gatilho em várias definições:
    - tendência por MM200 + MM50 > MM200: 28 a 38 eventos no total, **frequência insuficiente**, porque em 2025 quase não há tendência de alta;
    - fechamento acima da MM50 com inclinação: 17 a 24 OOS, insuficiente;
    - só a inclinação da MM50: a escolhida;
    - recuos de 1, 2 e 3 fechamentos;
    - saídas por MM5 e pela máxima anterior. Descartei as duas porque encurtam o trade para 2 a 4 dias e transformam a ideia em reversão, e não em direcional;
    - N de 5, 7 e 10.
  - Geometria neutra do bracket (os dois lados, de todos os dias) para a grade proposta.
- **Tentativas escondidas**: nenhuma no sentido de resultado. Nenhuma variante teve P&L, acerto ou retorno condicionado ao lado calculado. As escolhas (inclinação da MM50 no lugar da MM200, recuo de 3 dias, N ≤ 7) foram feitas só por frequência do gatilho, por coerência com o estilo direcional e pela geometria neutra. Por transparência, foram ~4 definições de tendência × 3 recuos × 3 saídas × 3 N olhadas **só em contagem de eventos**. O dataset BBAS3 D1 não tem nenhuma linha no `registry.jsonl` (BBAS3 M5 é outro dataset).

Relatório: reports/20261218-233626_recuo_tendencia_50d_BBAS3_D1
