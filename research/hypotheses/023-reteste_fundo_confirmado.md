# 023 · Reteste do fundo confirmado por volume, com realização antes do topo (S2 v2)
- Dataset: BBAS3 M5
- Modo: daytrade
- Estilo: price_action
- Estado: REJEITADA

## Padrão
No S2 original, a compra limitada no fundo só executava quando o preço já estava atravessando o nível, e o toque no suporte previa continuação de queda (acerto 3 a 5 pp abaixo do aleatório). A hipótese é que os retestes em que o candle **fecha de volta acima do fundo com volume menor que o do candle que fez o fundo** (teste de Wyckoff: a oferta secou) são os que seguram. Nesses casos, comprar e realizar antes do topo do recuo, como o usuário fez em 17/12, tem acerto acima do equilíbrio.

## Regras
Barras de 5 min, rotuladas pelo horário de abertura. Tudo é calculado no fechamento da barra atual e só com barras do mesmo pregão.

Definições (as mesmas de `src/quantlab/research/level_study.py`, para manter a comparação com o S2):
- **Fundo marcado**: barra `j` com `low[j]` estritamente menor que o `low` das 2 barras anteriores e das 2 seguintes. O fundo só passa a existir no fechamento da barra `j+2`.
- **Nível** `L = low[j]`. **Distância de stop do nível** `sd = ceil(L × 0,003 × 100) / 100` (0,3% de L, arredondado para cima em centavos).
- **Topo do recuo** `peak`: máxima das barras desde `j+1` até a barra anterior à atual, recalculada a cada barra. Quando um toque reinicia o nível (ver abaixo), `peak` volta a ser calculado a partir da barra seguinte ao toque.
- **Nível armado**: `peak ≥ L + 2 × sd` (o preço subiu pelo menos 2× o stop desde o fundo).
- **Nível morto**: se alguma barra tiver `low ≤ L − sd`, o nível é descartado.
- **Toque**: barra com `low ≤ L + 0,01`. Depois de um toque (gere sinal ou não), o nível precisa ser armado de novo, com `peak` reiniciado.
- `volume` = coluna `volume` do dataset.

Sinal de compra (só comprado) em qualquer barra `i` do pregão, desde que `i ≤ última barra do dia − 2`. A única restrição de horário é técnica: a execução na abertura de `i+1` não pode ser a abertura do último candle do pregão, nem a do dia seguinte. Na prática, o primeiro sinal possível sai por volta das 10:25-10:30, porque o fundo precisa de 2 candles de cada lado e depois de ser armado:
1. existe um nível armado com `L − sd < low[i] ≤ L + 0,01` (tocou, mas não chegou no stop). Se houver mais de um, usar o de maior `L`;
2. `close[i] > L` (o candle fechou de volta acima do fundo: o nível segurou no fechamento);
3. se `filtro_volume = True`: `volume[i] < volume[j]` (o reteste negocia menos que o candle que fez o fundo);
4. alvo calculado (abaixo) `≥ 0,40% × close[i]` (≈ 3× o custo de ida e volta). Se não, não opera;
5. não há posição aberta.

Posição (para o motor): `position = 1` da barra de sinal em diante, até a primeira barra em que `low ≤ L − sd` (stop) ou `high ≥ close_sinal + alvo` (alvo), ou até o fim do pregão. Nessa barra a posição volta a 0, e a estratégia pode gerar um novo sinal depois dela, em outro nível ou no mesmo nível, se ele for armado de novo. A entrada é na abertura da barra `i+1`, pela convenção do motor.

Sem saída por sinal. O motor zera na última barra do dia.

**Nota para o implementador e o orquestrador:** o motor não tem ordem limitada. Esta versão compra a mercado na abertura seguinte ao candle de rejeição, um "reteste confirmado". Ela continua sendo compra no reteste do fundo, mas paga 1 tick de slippage na entrada, que a limitada não pagaria. Isso é proposital: o diagnóstico do S2 mostra que justamente a execução da limitada no toque cria a seleção adversa.

## Risco e saída
Valores da amostra de pesquisa (BBAS3, mai/2022 a jan/2026, preço mediano R$ 21,73, tick = 0,046% do preço, range mediano de uma barra de 0,18% ≈ R$ 0,04):

- **Stop loss** (atrás da estrutura, no limite do usuário): nível `L − sd`, 0,3% abaixo do fundo. Distância passada ao motor: `stop = close[i] − (L − sd)`. Mediana de **0,45% ≈ R$ 0,09-0,10 ≈ 9-10 ticks** (p10 0,37%, p90 0,60%), cerca de **2× o range médio das 12 barras anteriores**. Para R$ 100 mil (~4.600 ações), ~R$ 450.
- **Stop gain** (antes da resistência, como o usuário realizou): `alvo = frac_alvo × (peak − close[i])`, com o `peak` lido na barra do toque. A distância mediana até o topo é de **0,675%**. Com `frac_alvo = 0,75`, o alvo fica em ~0,51% ≈ R$ 0,11 ≈ **11 ticks**, ~R$ 510 por R$ 100 mil. Com `frac_alvo = 1,0`, fica em ~0,675% ≈ **15 ticks**, ~R$ 675. O mínimo de 0,40% corta os retestes com recuo curto.
- **Custo de ida e volta (C)**: emolumentos de 2 × 0,023% mais 1 tick de slippage por lado (2 × ~0,046%) ≈ **0,14% ≈ 3 ticks ≈ R$ 140 por R$ 100 mil**. **Alvo/C ≈ 3,7×** (frac 0,75) e **≈ 4,9×** (frac 1,0). O piso de 0,40% garante pelo menos ~2,9×.
- **Acerto de equilíbrio** `p* = (S + C)/(T + S)`, com medianas: frac 0,75 → (0,45 + 0,14)/(0,51 + 0,45) ≈ **61%**; frac 1,0 → (0,45 + 0,14)/(0,675 + 0,45) ≈ **52%**.
- **Taxa de acerto esperada**: 50% a 58%. A referência dura vem dos estudos do S2: a entrada aleatória acertou 48% com alvo 1:1 e 36% a 38% com alvo no topo, e a compra no toque ficou 3 a 5 pp abaixo disso. O motivo para ficar acima do p* é a seleção pelo fechamento acima do nível com volume menor que o do fundo. Ela tenta separar os toques de continuação (vendedor agressivo, volume alto, fechamento abaixo) dos testes que seguram. **Expectativa honesta: a frac 0,75 precisa de ~61% e dificilmente chega lá. A frac 1,0 é a combinação com mais chance. Se o filtro de volume não acrescentar pelo menos ~5 pp sobre o aleatório, o S2 está esgotado em BBAS3.**
- **Perda máxima por trade, custos incluídos**: ~0,59% na mediana, **~R$ 590 por R$ 100 mil (0,6% do capital)**, e ~R$ 740 no p90. Um gap de barra além do stop pode piorar isso, mas é raro no M5 de BBAS3 (o estudo do S2 registrou 0% de saídas "abriu além").
- **Fração esperada de trades que chegam ao alvo**: ~35% a 45% com frac 0,75 e ~30% a 35% com frac 1,0. No estudo do S2 em BBAS3, o alvo no topo foi atingido em 26% a 31% dos trades, com entrada no fundo e alvo mais longe. Aqui a entrada fica ~0,13% acima do fundo e o alvo é parcial. Sem a janela, ~166 dos 757 sinais (22%) saem a partir das 16h, e 38 deles na última hora do pregão. Esses têm pouco tempo para chegar ao alvo e devem sair mais no fechamento. Estimativa geral: ~15% a 20% de saídas no fechamento. Peço ao validador que separe o resultado dos sinais da última hora.
- **Entradas por dia**: o alvo do usuário é sem limite, uma posição por vez e sem preço médio. Frequência descritiva, com o pregão inteiro: ~757 sinais sem o filtro de volume (~0,8 por dia, em 458 dos 929 pregões) e ~401 com o filtro (~0,43 por dia, em 277 pregões; por ano: 140 / 120 / 51 / 88 em 2022–2025). O máximo observado é de 6 sinais num dia. **Num dia ruim, 4 a 6 stops seguidos custariam 2,4% a 3,5% do capital.** Recomendo que o validador reporte a pior perda diária. Não há janela proibida além da técnica (não abrir posição para executar no último candle). Isso inclui a última hora, por escolha do usuário.

## Parâmetros
| nome | padrão | grade |
|---|---|---|
| frac_alvo | 1.0 | [0.75, 1.0] |
| filtro_volume | True | [False, True] |

Fixos, fora da grade: stop 0,3% abaixo do fundo (limite do usuário), fundo de 2+2 barras, arma em 2× o stop, pregão inteiro (só a restrição técnica do último candle), alvo mínimo de 0,40% do preço. Grade: **4 combinações**. A comparação `filtro_volume` False × True mede diretamente se a leitura de volume do Wyckoff acrescenta algo à confirmação simples.

Critério prévio, além dos `GATES`: a combinação `filtro_volume = True` precisa ter acerto maior que a `False` com o mesmo alvo. O resultado sem os 20 maiores trades precisa continuar positivo. O líquido por trade precisa ser positivo em pelo menos 3 dos 4 anos completos (2022 a 2025).

## Por que pode falhar
1. **O toque no suporte é informação de continuação, e não de defesa.** Foi o que os dois estudos do S2 mostraram em 10 ações. A confirmação simples (candle verde acima do nível) já tinha sido testada e acertou 40%, igual ao aleatório. Se o volume não separar os casos, a hipótese repete o resultado com menos trades.
2. **R:R ruim depois da confirmação.** Entrar no fechamento acima do fundo aumenta o stop para ~0,45% e encurta o alvo. O p* fica entre 52% e 61%, acima de todo acerto já visto no S2. O custo cheio do motor (~0,14%, com slippage na entrada) é maior que o do estudo (~0,08%).
3. **Amostra e concentração.** São ~401 sinais com o filtro, 51 em 2024. Os 22% de sinais depois das 16h podem ter pouco tempo para chegar ao alvo. O walk-forward vai ter poucas centenas de trades, e um punhado de dias de recuperação forte pode carregar o resultado. Em dias de queda, vários stops seguidos num só pregão (até 6 sinais) concentram as perdas.

## Por que é conservadora
Cada trade nasce com stop atrás do fundo, no limite de 0,3% definido pelo usuário (≈ 2 ranges de barra), e com alvo antes da resistência, como o usuário opera de verdade. A perda por trade é de ~0,6% de R$ 100 mil, sem preço médio, sem pirâmide e com uma posição por vez. Só se compra depois que o candle mostrou que o nível segurou e que a pressão vendedora diminuiu, e não enquanto o preço está atravessando o fundo.

## Origem
- **Setup de partida: S2 do usuário** (`research/setups-do-usuario.md`), compra no reteste do fundo em BBAS3 M5. Foram preservados o fundo de 2+2 candles, a arma em 2× o stop, o stop de 0,3% abaixo do fundo, só compra e o alvo derivado do topo do recuo. **Mudanças (2), cada uma ligada a um problema do diagnóstico:**
  1. **Entrada**: no lugar da limitada no toque, compra na abertura seguinte a um candle que tocou o fundo, **fechou acima dele e negociou menos volume que o candle do fundo**. Ataca a seleção adversa da limitada, que só executa com o preço caindo contra, e o achado de que o toque prevê continuação. A peça de volume vem do Wyckoff: teste do suporte com volume baixo, esforço × resultado (Wyckoff; Weis, *Trades About to Happen*, citado de memória). A confirmação simples sem volume entra na grade como controle.
  2. **Saída**: alvo em fração do caminho até o topo do recuo. Ataca o achado da operação real de 17/12: o usuário realizou em ~15,43–15,47, antes do topo, enquanto a regra mirava 15,56 e acabou estopada.
- Peças do repertório: Turtle Soup/spring (Connors & Raschke, *Street Smarts*) é parente desta ideia e falhou em VBBR3 (005) e no WDO (012). Aqui a justificativa é a leitura de volume, e não o falso rompimento.
- **Tentativas anteriores nesta família**, fora do `registry.jsonl` mas a contar no DSR: S2 rodada 1 (6 variantes × 10 ações, incluindo a confirmação simples) e rodada 2 (alvo na resistência e 1:1, 4 variantes). São ~10 variantes do S2, todas negativas. Em BBAS3_M5 o registro já tem 10 linhas (hipótese 002).
- **Exploração descritiva** (`research/scratch/s2_reteste_descritivo.py`, sem P&L e sem olhar o que acontece depois do sinal): horários das barras, preço e range típicos, contagem de toques armados (996), sinais confirmados (757), sinais confirmados com volume (401), distâncias de stop e até o topo, distribuição por hora e por ano. A contagem foi refeita com o pregão inteiro, depois de o orquestrador apontar que a primeira versão (janela das 10:30 a 60 min antes do fechamento: 831 / 633 / 360) saía do alvo do usuário. **1 tentativa escondida**: considerei um filtro "candle de toque acima da VWAP do dia" e descartei só pela frequência (96 sinais com a janela antiga, 135 com o pregão inteiro), sem olhar resultado.

## Notas de implementação
- Módulo `src/quantlab/strategies/reteste_fundo_confirmado.py`. Fundo confirmado no fechamento de j+2 (mesma lógica causal de `level_study.py`); `peak` reiniciado a cada toque (`low <= L + 0,01`); nível morre em `low <= L - sd`.
- O motor aplica `stop`/`target` como distância a partir da **abertura** de i+1, não do close do sinal. Distâncias medidas no close do sinal (`stop = close - (L - sd)`, `alvo = frac * (peak - close)`), então o nível absoluto efetivo desloca-se pelo gap close-abertura. Para o controle de posição, a estratégia recalcula os níveis com a abertura de i+1 (conhecida no fechamento dessa barra), idênticos aos do motor.
- Nenhum sinal na barra em que o stop/alvo disparou (o motor bloquearia a reentrada); novo sinal só da barra seguinte.
- Sinais gerados nas barras i <= última barra do dia - 2. Smoke test: 330 trades (hipótese estimava ~401 só como contagem descritiva, sem o bloqueio de posição aberta).

Relatório: reports/20261219-002749_reteste_fundo_confirmado_BBAS3_M5
