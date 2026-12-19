# 021 · Rompimento do fechamento de 10 pregões no BBAS3: seguir o novo extremo de fechamento por até 7 pregões, com stop de 1,5 ATR, posição dimensionada para 2% de risco e bloqueio das janelas de resultado
- Dataset: BBAS3 D1
- Modo: swing
- Estilo: momentum
- Estado: REJEITADA

## Padrão
Quando o BBAS3 fecha acima do maior fechamento dos 10 pregões anteriores (ou abaixo do menor), o movimento continua na mesma direção nos 5 a 7 pregões seguintes com frequência suficiente para que o alvo de 1,5 stop seja atingido antes do stop mais vezes do que na geometria neutra (34% entre os resolvidos), e para que as saídas por tempo tenham deriva média a favor. A queda é o espelho.

A hipótese troca de família, como o validador pediu. A 020 comprava o recuo de 3 fechamentos contra o movimento curto e perdeu antes dos custos: o recuo tendeu a continuar (35,5% de alvos entre os resolvidos contra 39% neutros). Aqui a entrada é a favor do movimento curto, no rompimento, e o stop sai de dentro do ruído diário (1,5 ATR em vez de ~0,9 ATR), com posição parcial para manter o risco em ~2% do capital.

## Regras
Barras D1 ajustadas por proventos. Tudo é calculado no fechamento do dia t, com dados até t. A execução é na abertura de t+1, pela convenção do motor.

Indicadores:
- `atr` = ATR(14) de Wilder: true range = max(high − low, |high − close(t−1)|, |low − close(t−1)|), `ewm(alpha=1/14, adjust=False)`.
- `max10(t)` = máximo de `close(t−1) … close(t−10)`; `min10(t)` = mínimo dos mesmos 10 fechamentos (o fechamento de t não entra).
- `max5(t)` / `min5(t)` = máximo / mínimo de `close(t−1) … close(t−5)`.
- Aquecimento: os 30 primeiros pregões não operam.

Gatilho no fechamento de t:
- **Compra** (`lado = +1`): `close(t) > max10(t)`.
- **Venda** (`lado = −1`): `close(t) < min10(t)`.
- (Os dois não podem ocorrer no mesmo dia.)

Tamanho da posição, fixado no dia do gatilho e mantido igual durante toda a janela (para o motor não fazer ajustes parciais):
- `stop_dist(t) = k × atr(t)`.
- `frac = min(1; 0,02 × close(t) / stop_dist(t))`. Isso faz a perda no stop ficar em ~2% do capital de R$ 100 mil.
- Posição alvo = `lado × frac`.

Janela de resultado trimestral (igual à 020, causal):
- `bloq(t)` = verdadeiro se `t + BDay(1)` (próximo dia útil de segunda a sexta, sem olhar o índice futuro) cai entre os dias **1 e 15 de fevereiro, maio, agosto ou novembro**.
- Com `bloq(t)`, a posição alvo é 0: fecha posição aberta na abertura do primeiro pregão da janela e impede entradas dentro dela.

Máquina de estados (uma posição por vez):
- Se a posição alvo de t−1 é 0, há gatilho em t, `bloq(t)` é falso e t ≥ 30, abre-se uma **janela de N barras**: a posição alvo é `lado × frac` de t até t+N−1, inclusive. O motor entra na abertura de t+1 e, se nada bater, sai na abertura de t+N.
- **Saída por sinal (canal de saída, à moda das Tartarugas com metade do canal de entrada):** dentro da janela, se for comprado e `close(s) < min5(s)`, ou vendido e `close(s) > max5(s)`, a posição alvo passa a 0 a partir de s (o motor sai na abertura de s+1). O rompimento falhou.
- A janela também termina se `bloq` ficar verdadeiro.
- Gatilhos novos dentro da janela são ignorados (inclusive o gatilho oposto, que de qualquer forma implica a saída por sinal acima).
- Depois de uma saída por stop ou alvo, a posição alvo continua em `lado × frac` até o fim da janela ou até a saída por sinal, para o motor não reentrar. Para abrir outra posição, é preciso pelo menos uma barra com posição alvo 0 e um gatilho novo.

Stop e alvo devolvidos ao motor (distâncias em R$ a partir do preço de entrada, lidas na barra do sinal e fixas): `stop = k × atr(t)`, `target = m × stop`.

## Risco e saída
Números da amostra de pesquisa (998 pregões, 20/12/2021 a 15/12/2025, sem holdout, sem P&L): ATR(14) mediano de 2,17% do preço (R$ 0,44 por ação); preço mediano R$ 21,20; último fechamento R$ 22,01.

- **Stop loss**: `1,5 × ATR(14)` do dia do sinal. Mediana de **3,26% do preço** (p10 2,34%; p90 4,73%), cerca de **R$ 0,72 por ação a R$ 22**. Com `frac` mediano de **0,61** (p10 0,42; p90 0,85; `frac` = 1 em só 1% dos dias), a posição típica é de ~R$ 61 mil (~2.770 ações), e a perda no stop é de **~R$ 2.000 por R$ 100 mil** de capital, por construção.
- **Stop gain**: `m × stop`, padrão m = 1,5: **2,25 ATR, ~4,9% do preço, ~R$ 1,08 por ação, ~R$ 3.000 por R$ 100 mil** de capital (com a posição parcial). Na grade, m = 2,0 dá 3 ATR, ~6,5%, ~R$ 4.000.
- **Mesmo dia (`stop_both`)**: o range diário passa de 2,5 × 1,5 ATR em 0,1% dos dias. Na geometria neutra, 0,0% dos trades. Irrelevante.
- **Saída por tempo**: N = 7 pregões (grade 5 e 7). Mais a saída por sinal (fechamento além do extremo de 5 dias contra a posição) e o bloqueio de resultado.
- **Custo de ida e volta (C)**: taxas de swing 2 × 0,030% + 1 tick por lado (2 × R$ 0,01 / R$ 21,2 ≈ 0,094%) ≈ **0,154% do nocional**, ~R$ 94 numa posição de R$ 61 mil. O motor cobra também o CDI sobre a fração investida (~0,052% por dia; ~0,2 a 0,3% em 4 a 6 pregões de duração).
  - **Alvo/C**: 4,9% / 0,154% ≈ **32×** com m = 1,5; ≈ 42× com m = 2,0. Com o CDI somado ao custo, ~11× e ~14×.
- **Acerto de equilíbrio** `p* = (S + C)/(T + S)` entre os trades resolvidos por stop/alvo:
  - m = 1,5: (3,26 + 0,154)/(4,89 + 3,26) = **41,9%** (~44% com o CDI);
  - m = 2,0: 3,414/(6,52 + 3,26) = **34,9%** (~37% com o CDI).
- **Geometria neutra** (os dois lados, todos os dias, entrada na abertura seguinte, stop 1,5 ATR, stop primeiro no mesmo dia, sem o lado do sinal):

  | N | m | alvo | stop | tempo | alvo entre resolvidos |
  |---|---|---|---|---|---|
  | 5 | 1,5 | 12% | 28% | 59% | 30% |
  | 5 | 2,0 | 5% | 29% | 66% | 16% |
  | 7 | 1,5 | 19% | 36% | 45% | 34% |
  | 7 | 2,0 | 9% | 37% | 54% | 19% |

  Atenção: com o stop fora do ruído, **a maior parte dos trades sai por tempo** (45 a 66% na geometria neutra). O resultado vai depender menos do bracket e mais da **deriva média dos trades que saem por tempo**. O p* acima vale só para a parte resolvida; o critério que importa é se a soma (alvos − stops + deriva das saídas por tempo − custos) é positiva. A saída por sinal (canal de 5) corta parte dos rompimentos que falham antes do stop.
- **Taxa de acerto esperada**: ~42 a 46% de alvos entre os resolvidos no padrão (contra 34% neutros), e deriva média levemente a favor nas saídas por tempo. O acerto total (trades com P&L positivo) deve ficar perto de 45 a 50%, com payoff ~1,2 a 1,5. Os argumentos:
  1. **Diagnóstico da 020**: o movimento de 3 dias do BBAS3 continuou mais do que reverteu (alvos 4 pp abaixo da geometria neutra ao comprar a fraqueza). Se isso é continuação real, seguir o rompimento captura o mesmo efeito do lado certo. Ressalva: é o resultado de uma única hipótese rejeitada, com 72 trades.
  2. **Momentum de séries temporais** na escala de semanas (Moskowitz, Ooi & Pedersen, 2012) e a lógica das Tartarugas (rompimento de canal com saída na metade do canal; Faith, *Way of the Turtle*), aqui encurtada para 10/5 dias para ter frequência num único ativo. Citado de memória.
  3. **Fluxo**: um novo extremo de 10 fechamentos no BBAS3 costuma coincidir com notícia (crédito, agro, governo) que o mercado digere em vários pregões, e com stops de quem estava do outro lado. Conjectura, não medida.
- **Perda máxima por trade (custos incluídos)**: ~2,0% + 0,094% ≈ **R$ 2.094 por R$ 100 mil**. Num **gap de 2× o stop**: ~R$ 4.094 (4,1% do capital). Gaps de abertura maiores que 1,5 ATR: **0,6% dos dias** (6 em 998); maior que 3 ATR (2× o stop): **1 dia** (resultado de maio/2025, dentro da janela de bloqueio). Na geometria neutra, ~2 a 3% dos trades saem por gap além do stop.
- **Frequência esperada** (contagem descritiva do gatilho com a máquina de estados e o bloqueio, supondo janelas de N barras cheias; a saída por sinal só pode aumentar a contagem):
  - **N = 7**: 78 entradas na pesquisa (~1,6 por mês) e **~39 no trecho OOS do walk-forward** (494 pregões desde 27/12/2023), 18 compras e 21 vendas. Por ano: 17 / 22 / 18 / 21 (2022–2025).
  - **N = 5**: 97 entradas (~2,0 por mês) e **~46 OOS** (21 compras, 25 vendas).
  - Toda a grade passa de 30 OOS com folga de 30 a 50%. Exposição estimada: ~35 a 40% dos pregões.
  - **Fração esperada que chega ao alvo**: ~22 a 25% dos trades no padrão (19% neutros), ~33% no stop e o restante por tempo ou sinal.
- **Vendas**: ~54% dos trades OOS são vendidos (a ponta comprada sozinha dá só ~18 a 21 trades OOS, abaixo dos 30; por isso as duas pontas). Aluguel do BBAS3 de ~0,5 a 2% a.a., em ~5 a 7 pregões: **0,01 a 0,06% do nocional por trade**, menos de 1,5% do alvo. Não muda a conclusão. O motor já cobra o CDI também sobre a posição vendida, o que é conservador.

## Parâmetros
| nome | padrão | grade |
|---|---|---|
| `m` (alvo em múltiplos do stop) | 1,5 | 1,5 · 2,0 |
| `n_dias` (saída por tempo, pregões) | 7 | 5 · 7 |
| `k` (stop em ATR) | 1,5 | fixo em 1,5 |

Ficam fixos, com valores padrão: canal de entrada de 10 fechamentos, canal de saída de 5 (metade, como nas Tartarugas), ATR(14), risco-alvo de 2% para o tamanho, bloqueio dos dias 1 a 15. São 3 parâmetros contando o stop e uma grade de **4 combinações**. Com as 6 da 020, o dataset BBAS3 D1 vai para 10 tentativas.

## Por que pode falhar
1. **Reversão de curto prazo em vez de continuação.** Na literatura de ações, o retorno de 1 semana a 1 mês tende a **reverter** (Jegadeesh, 1990; Lehmann, 1990), e o momentum só aparece de 3 a 12 meses. Um extremo de 10 dias está bem nessa faixa de reversão. O resultado ruim da 020 pode ter sido ruído (72 trades) e não continuação. Se for assim, o rompimento compra topos locais, e a saída por sinal e o stop serão atingidos com mais frequência que na geometria neutra.
2. **Lucro concentrado em poucos choques.** Rompimentos que andam muito costumam ser eventos de notícia (eleição de 2022, crédito do agro e resultado de 2025, intervenção política). Com 39 a 46 trades OOS, 2 ou 3 trades grandes podem decidir o sinal do Sharpe. O validador deve checar o resultado sem os 5 e 10 maiores trades e por ano e lado. Como o alvo trava o ganho em ~3 ATR, a cauda a favor é limitada, mas a cauda contra (gap além do stop) não é.
3. **Saídas por tempo dominantes e mercado lateral.** Com stop em 1,5 ATR, metade dos trades sai por tempo. Em 2024–2025 o BBAS3 andou de lado e em queda (−4% e −5%): rompimentos de 10 dias numa faixa lateral tendem a ser falsos e a sair por sinal ou tempo com pequena perda, que, somada ao custo e ao CDI, corrói o resultado. Além disso, o bloqueio de resultado é aproximado (uma divulgação fora dos dias 1 a 15 pega a posição aberta) e o risco político não tem calendário.

## Por que é conservadora
Cada posição é dimensionada para perder no máximo ~2% do capital no stop (posição típica de ~60% do capital), o stop fica fora do ruído diário (1,5 ATR), o alvo paga ~32 vezes o custo, e nenhuma posição dura mais de 7 pregões. A estratégia sai do mercado antes das janelas de resultado, que concentram os maiores gaps do BBAS3, e corta o trade se o rompimento falhar (fechamento além do extremo de 5 dias contra), sem preço médio, sem pirâmide. Um gestor de risco vê uma perda típica de ~R$ 2,1 mil por R$ 100 mil e um gap de 2× o stop de ~R$ 4,1 mil, que aconteceu uma vez em 4 anos e caiu dentro da janela bloqueada.

## Origem
- **Fontes**: rompimento de canal de Donchian e regras das Tartarugas (Faith, *Way of the Turtle*: entrada no rompimento de 20 dias, saída no extremo de 10, ou seja, saída com metade do canal), encurtadas para 10/5 e aplicadas sobre fechamentos, como em versões de momentum de séries temporais (Moskowitz, Ooi & Pedersen, 2012). Dimensionamento por volatilidade com risco fixo por trade, também à moda das Tartarugas. Tudo citado de memória.
- **Variação ou refinamento**: troca de família depois da 020 (recuo a favor da MM50, rejeitada). Usa o diagnóstico do validador: entrada a favor do movimento, stop de 1,5 ATR com posição parcial para o risco de 2%, bloqueio de resultado e teto de risco mantidos. O filtro de regime pelo IBOV/bancos sugerido pelo validador ficou de fora porque precisaria de outro dataset (IBOV D1) ainda não auditado no laboratório, e porque reduziria a frequência abaixo de 30 OOS.
- **O que olhei nos dados** (`research/scratch/swing_bbas3_mom_freq.py`, `swing_bbas3_mom_freq2.py`, `swing_bbas3_mom_freq3.py`, `swing_bbas3_mom_geom.py`; só `store.load("BBAS3", "D1")`, sem holdout, sem P&L, sem retorno condicionado ao lado):
  - Contagem de gatilhos (pesquisa e OOS, por lado e por ano) com a máquina de estados e o bloqueio, para: Donchian de 10 e 20 dias por máxima/mínima, com e sem filtro de inclinação da MM50, só compra e as duas pontas, N = 5, 7, 10, 15; dia de expansão de range (1,3 e 1,5 ATR, fechamento no terço extremo, com e sem volume relativo ≥ 1,3 ou 1,5); rompimento de NR7; Donchian de 5 dias; Donchian de 10 por fechamento, com e sem bloqueio.
  - Resultado da contagem: rompimentos por máxima/mínima de 10 e 20 dias dão 9 a 33 trades OOS (insuficientes ou sem folga); só compra dá 9 a 21; dia de expansão com volume dá 4 a 13; NR7 dá 25 a 30. O rompimento por **fechamento** de 10 dias com bloqueio dá 39 (N = 7) e 46 (N = 5), a única família de momentum de dias com folga sobre os 30 OOS. A escolha foi feita só pela frequência.
  - Geometria neutra do bracket para k = 1,5 e 2,0, m = 1,0 e 1,5, N = 5 e 7; distribuição do stop em % e do `frac`; gaps de abertura contra o stop; frequência de `stop_both`. k = 2,0 ficou de fora porque deixa 67 a 78% dos trades saindo por tempo (vira "segurar N dias", não bracket). m = 1,0 ficou de fora por coerência com momentum (deixar o ganho correr até o tempo).
- **Tentativas escondidas**: nenhuma no sentido de resultado. Nenhuma variante teve P&L, acerto ou retorno condicionado ao lado calculado. Por transparência: ~10 famílias de gatilho × 2 a 4 N foram olhadas **só em contagem de eventos**, e ~8 combinações de bracket só na geometria neutra (sem sinal). O dataset BBAS3 D1 tem 6 tentativas registradas (020); esta proposta soma 4.

Relatório: reports/20261218-234451_rompimento_fechamento_10d_BBAS3_D1
