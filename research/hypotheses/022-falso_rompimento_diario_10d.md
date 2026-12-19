# 022 · Falso rompimento do extremo de 10 pregões no BBAS3 D1 (Turtle Soup e Turtle Soup +1): operar a volta para dentro da faixa, stop atrás do pavio que falhou, alvo dentro da faixa e saída em até 7 pregões
- Dataset: BBAS3 D1
- Modo: swing
- Estilo: price_action
- Estado: REJEITADA

## Padrão
Quando o BBAS3 fura a mínima dos 10 pregões anteriores e fecha de volta acima dela (no mesmo dia ou no dia seguinte), quem vendeu o rompimento e os stops abaixo da mínima já foram executados, e o preço tende a voltar para dentro da faixa nos dias seguintes. A máxima é o espelho. O stop fica atrás do extremo que falhou: se o preço fechar além dele, a ideia está errada.

A hipótese muda de **informação**, como o validador pediu. A 020 (fade de 3 fechamentos) e a 021 (rompimento de 10 fechamentos) só olhavam fechamentos e deram bruto ≤ 0 nos dois sentidos. Aqui o gatilho usa a **rejeição dentro do dia** (a mínima/máxima furou o nível e o fechamento voltou), ou seja, um rompimento que **falhou**, e não um movimento de fechamento.

## Regras
Barras D1 ajustadas por proventos. Tudo é calculado no fechamento do dia t, com dados até t. A execução é na abertura de t+1, pela convenção do motor.

Indicadores:
- `atr(t)` = ATR(14) de Wilder: true range = max(high − low, |high − close(t−1)|, |low − close(t−1)|), `ewm(alpha=1/14, adjust=False)`.
- `minD(t)` = mínimo de `low(t−1) … low(t−10)`; `maxD(t)` = máximo de `high(t−1) … high(t−10)` (o dia t não entra).
- Aquecimento: os 30 primeiros pregões não operam.

Gatilho de compra (spring / Turtle Soup) no fechamento de t, qualquer um dos dois:
- **A (mesmo dia)**: `low(t) < minD(t)` e `close(t) > minD(t)`.
- **B (+1, Connors & Raschke)**: `close(t−1) < minD(t−1)` e `close(t) > minD(t−1)`.
- Extremo da estrutura: `ext(t) = min(low(t), low(t−1))`.

Gatilho de venda (upthrust) no fechamento de t, espelho:
- **A**: `high(t) > maxD(t)` e `close(t) < maxD(t)`.
- **B**: `close(t−1) > maxD(t−1)` e `close(t) < maxD(t−1)`.
- Extremo: `ext(t) = max(high(t), high(t−1))`.

Se compra e venda dispararem no mesmo dia, não há trade.

Distâncias e tamanho, fixados no dia do gatilho e mantidos durante a janela:
- Compra: `stop(t) = max(close(t) − ext(t) + 0,25·atr(t); k·atr(t))`. Venda: `stop(t) = max(ext(t) − close(t) + 0,25·atr(t); k·atr(t))`. Ou seja, o stop fica 0,25 ATR atrás do pavio que falhou, mas nunca a menos de k ATR da entrada.
- `target(t) = m × stop(t)`.
- `frac(t) = min(1; 0,02 × close(t) / stop(t))` (perda no stop ≈ 2% do capital).
- Posição alvo = `lado × frac(t)`.

Bloqueio de resultado (igual à 020/021, causal): `bloq(t)` = verdadeiro se `t + BDay(1)` cai entre os dias 1 e 15 de fevereiro, maio, agosto ou novembro. Com `bloq(t)`, a posição alvo é 0 (fecha na abertura do primeiro pregão da janela e não abre trade nela).

Máquina de estados (uma posição por vez):
- Se a posição alvo de t−1 é 0, há gatilho em t, `bloq(t)` é falso e t ≥ 30, abre-se uma janela de N barras: posição alvo `lado × frac(t)` de t até t+N−1. O motor entra na abertura de t+1 e, se nada bater, sai na abertura de t+N.
- **Saída por sinal (estrutura invalidada)**: dentro da janela, se comprado e `close(s) < ext(t)`, ou vendido e `close(s) > ext(t)`, a posição alvo passa a 0 a partir de s (saída na abertura de s+1). O falso rompimento virou rompimento de verdade.
- A janela também termina se `bloq` ficar verdadeiro.
- Gatilhos novos dentro da janela são ignorados.
- Depois de saída por stop ou alvo, a posição alvo continua em `lado × frac(t)` até o fim da janela ou até a saída por sinal (para o motor não reentrar). Uma nova posição exige pelo menos uma barra com posição alvo 0 e um gatilho novo.

Devolver ao motor `position`, `stop = stop(t)` e `target = target(t)` (em R$ a partir da entrada, lidos na barra do sinal).

Gap noturno: a entrada é na abertura de t+1, e o stop é uma distância a partir dessa entrada, não um preço. No gatilho, o gap de t para t+1 tem mediana 0 (p10 −0,18 ATR, p90 +0,27 ATR, em unidades a favor do lado), então o nível real do stop fica, em geral, a menos de 0,3 ATR de onde foi pensado (atrás do pavio). Um gap grande a favor encarece a entrada mas não muda o risco em R$; um gap grande contra na abertura de t+1 já põe o trade perto do stop, o que é aceito como parte do risco.

## Risco e saída
Números da amostra de pesquisa (998 pregões, 20/12/2021 a 15/12/2025, sem holdout, sem P&L): ATR(14) mediano 2,17% do preço; preço mediano R$ 21,20; último fechamento R$ 22,01 (ATR R$ 0,54).

- **Stop loss**: `max(estrutura + 0,25 ATR; 1,25 ATR)`. Nos 71 gatilhos (N = 7), mediana **1,25 ATR = 2,88% do preço** (p10 2,03%; p90 4,20%; máximo 12,8% num dia de range extremo), **~R$ 0,59 por ação** (R$ 0,63 a R$ 22). A estrutura passa do piso de 1,25 ATR em 21% dos casos. Com `frac` mediano de **0,69** (p10 0,48; p90 0,98), a posição típica é de ~R$ 69 mil e a perda no stop é de **~R$ 2.000 por R$ 100 mil** de capital, por construção.
- **Stop gain**: `m × stop`. Padrão m = 1,0: ~1,25 ATR, **~2,9%, ~R$ 0,60 por ação, ~R$ 2.000 por R$ 100 mil**. m = 1,5: ~1,9 ATR, ~4,3%, ~R$ 3.000. O alvo fica **dentro da faixa**: a distância da entrada até o lado oposto dos 10 dias (o próximo nível) tem mediana de 2,5 ATR (p10 1,4; p25 1,95), então o alvo é tomado antes da resistência óbvia na grande maioria dos casos.
- **Mesmo dia (`stop_both`)**: range diário maior que 2,5 ATR (stop + alvo com m = 1) em 12 dias de 998; na geometria neutra, 0,0% dos trades.
- **Saída por tempo**: N = 7 pregões (grade 5 e 7), mais a saída por estrutura (fechamento além do pavio) e o bloqueio de resultado.
- **Custo de ida e volta (C)**: taxas de swing 2 × 0,030% + 1 tick por lado (2 × R$ 0,01 / R$ 21,2 ≈ 0,094%) ≈ **0,154% do nocional** (~R$ 106 numa posição de R$ 69 mil). O motor também cobra o CDI sobre a fração investida (~0,05% ao dia; ~0,15 a 0,25% por trade de 3 a 5 pregões).
  - **Alvo/C**: 2,88% / 0,154% ≈ **19×** com m = 1,0; ≈ **28×** com m = 1,5. Com o CDI somado ao custo, ~8× e ~12×.
- **Acerto de equilíbrio** `p* = (S + C)/(T + S)` entre os resolvidos:
  - m = 1,0: (2,88 + 0,154)/(2,88 + 2,88) = **52,7%** (~55% com o CDI);
  - m = 1,5: 3,034/(4,32 + 2,88) = **42,1%** (~44% com o CDI).
- **Geometria neutra** (todos os dias, os dois lados somados, entrada na abertura seguinte, stop 1,25 ATR, stop primeiro, sem sinal):

  | N | m | alvo | stop | tempo | alvo entre resolvidos |
  |---|---|---|---|---|---|
  | 5 | 1,0 | 36% | 36% | 29% | 50% |
  | 7 | 1,0 | 41% | 41% | 18% | 50% |
  | 5 | 1,5 | 19% | 37% | 45% | 34% |
  | 7 | 1,5 | 26% | 43% | 31% | 38% |

  Com m = 1,0 e N = 7, só ~18% sai por tempo: o bracket decide, e a resposta da 021 (alvo longe demais para o horizonte) foi levada em conta.
- **Taxa de acerto esperada**: ~56 a 58% de alvos entre os resolvidos com m = 1,0 (contra 50% neutros e p* de 53 a 55%), ~45% com m = 1,5. A folga é pequena e honesta. Os argumentos:
  1. **Mecânica do falso rompimento** (Connors & Raschke, *Street Smarts*, Turtle Soup; Wyckoff, spring/upthrust): a mínima de 10 dias concentra stops de comprados e ordens de rompimento de vendedores. Quando o fechamento volta para dentro, esses fluxos já foram consumidos e os vendidos do rompimento ficam presos, com stop logo acima. Esse é um efeito de **estrutura e fluxo**, diferente da continuação/reversão de fechamentos que a 020/021 testaram.
  2. **Informação nova**: as duas hipóteses anteriores não usavam o pavio. Aqui o gatilho exige um extremo intradiário rejeitado, o que separa os rompimentos que falharam dos que seguiram (estes ficam fora, e era justamente onde a 020 perdia comprando fraqueza que continuou).
  3. **Stop na estrutura**: a saída por sinal corta o trade se o fechamento confirmar o rompimento, normalmente antes do stop de preço, o que deve deixar a perda média dos perdedores abaixo de 1 stop cheio.
- **Perda máxima por trade (custos incluídos)**: ~2,0% + 0,11% ≈ **R$ 2.100 por R$ 100 mil**. Num **gap de 2× o stop**: ~R$ 4.100 (4,1%). Gaps de abertura maiores que 1,25 ATR: **12 dias em 998 (1,2%)**; maiores que 2,5 ATR (2× o stop mínimo): **4 dias** (inclui eleição de 2022 e resultado de maio/2025, este dentro da janela de bloqueio).
- **Frequência esperada** (contagem descritiva com a máquina de estados e o bloqueio, supondo janelas cheias; a saída por estrutura só pode aumentar a contagem):
  - **N = 7**: 71 entradas na pesquisa (~1,5 por mês), **~37 no trecho OOS** (19 compras, 18 vendas). Por ano: 14 / 20 / 16 / 21 (2022–2025).
  - **N = 5**: 81 entradas (~1,7 por mês), **~41 OOS** (22 compras, 19 vendas).
  - Folga sobre os 30 OOS: 23 a 37%. A saída por estrutura libera a janela mais cedo nos trades errados, o que deve somar alguns trades.
  - **Fração que chega ao alvo**: ~40 a 45% dos trades com m = 1,0 (41% neutros com N = 7); ~25 a 30% com m = 1,5.
- **Vendas**: ~metade dos trades são vendidos (a ponta comprada sozinha dá 22 a 25 trades OOS, abaixo dos 30). Aluguel do BBAS3 de ~0,5 a 2% a.a., em 3 a 7 pregões: **0,01 a 0,06% do nocional por trade**, de 0,3 a 2% do alvo. Não muda a conclusão.

## Parâmetros
| nome | padrão | grade |
|---|---|---|
| `m` (alvo em múltiplos do stop) | 1,0 | 1,0 · 1,5 |
| `n_dias` (saída por tempo, pregões) | 7 | 5 · 7 |
| `k` (piso do stop em ATR) | 1,25 | fixo em 1,25 |

Ficam fixos: faixa de 10 pregões, folga de 0,25 ATR atrás do pavio, ATR(14), risco-alvo de 2% para o tamanho, bloqueio dos dias 1 a 15. Grade de **4 combinações**; o dataset BBAS3 D1 vai de 10 para 14 tentativas.

## Por que pode falhar
1. **Não há nada para capturar no BBAS3 D1 nessa escala.** A 020 e a 021 deram bruto ≤ 0 nos dois sentidos, com Sharpe de treino negativo em todas as janelas. O pavio pode ser só ruído: num ativo sem vantagem de direção em 3 a 10 dias, a folga de 3 a 5 pp sobre o p* é exatamente o tamanho do erro de estimação com 37 a 41 trades OOS, e os custos mais o CDI (~0,3% por trade) comem uma vantagem pequena. A Turtle Soup intradiária já falhou em VBBR3 M5 (005), em outro ativo e escala.
2. **Falsos rompimentos que viram tendência.** Em choques (eleição de 2022, crédito do agro, risco político, resultado fora dos dias 1 a 15), o "falso" rompimento é só a primeira barra de um movimento grande, e o gap seguinte passa do stop. Com o tamanho parcial, um gap de 2× custa ~4% do capital; dois desses num ano apagam ~4 alvos.
3. **Frequência no limite e operação da ponta ruim.** A folga sobre 30 trades OOS é de 23 a 37%, e a ponta vendida é obrigatória para chegar lá. Na 020/021 a ponta comprada foi menos ruim que a vendida (pista achada pelo validador olhando o resultado; declarada aqui e **não** usada para desenhar a regra). Se isso se repetir, as vendas carregam o resultado para baixo. O validador deve abrir por lado, por ano e sem os 5/10 maiores trades.

## Por que é conservadora
Toda posição nasce com stop atrás do pavio que invalidou a ideia (nunca a menos de 1,25 ATR), dimensionada para perder ~2% do capital, com alvo dentro da faixa de 10 dias, antes do próximo nível, e saída em no máximo 7 pregões ou no primeiro fechamento que confirme o rompimento. Não carrega nas janelas de resultado, não faz preço médio nem pirâmide, e o ganho por trade é travado em ~1 stop: a estratégia só funciona se ganhar em muitos trades normais, não numa cauda.

## Origem
- **Fontes**: Turtle Soup e Turtle Soup +1 de Connors & Raschke (*Street Smarts*, 1995; original com faixa de 20 dias e entrada no próprio dia), spring/upthrust de Wyckoff. Adaptação: faixa de 10 dias e gatilho no fechamento (exige o fechamento de volta para dentro, entrada na abertura seguinte), stop atrás do pavio com piso em ATR, dimensionamento por risco fixo à moda das Tartarugas. Citado de memória.
- **Variação ou refinamento**: troca de família e de informação depois de 020 (fade de fechamentos, direcional) e 021 (rompimento de fechamentos, momentum), ambas rejeitadas com bruto ≤ 0. Mantidos do diagnóstico: stop fora do ruído (≥ 1,25 ATR), posição parcial para 2% de risco, bloqueio de resultado e alvo curto o bastante para o horizonte (o OOS da 021 teve só 14% de alvos com 1,5 a 2 stops). A sugestão do validador de painel de ativos ou IBOV ficou de fora por exigir datasets ainda não auditados.
- **O que olhei nos dados** (`research/scratch/swing_bbas3_pa_freq.py`, `swing_bbas3_pa_freq2.py`, `swing_bbas3_pa_geom.py`; só `store.load("BBAS3", "D1")`, sem holdout, sem P&L, sem retorno condicionado ao lado):
  - Contagem de gatilhos com máquina de estados e bloqueio para a Turtle Soup de mesmo dia com faixas de 5, 10 e 20 dias e N = 5, 7, 10, só compra e as duas pontas: 18 a 41 trades OOS; só compra, 18 a 29 (insuficiente). Com a variante +1 somada: D = 10 dá 41 (N = 5) e 37 (N = 7); D = 20 dá 38 e 35. Escolhi D = 10 + variante +1 por frequência e por ser a faixa já usada na 021 (sem novo parâmetro livre); N = 10 ficou de fora por cair a 28–31 OOS.
  - Geometria dos gatilhos em ATR: entrada até o pavio (mediana 0,64), fechamento até o pavio (0,58), entrada até o lado oposto da faixa (2,5 para D = 10; 3,6 para D = 20), gap de t para t+1 no gatilho. Distribuição do stop final, do `frac` e da parcela em que a estrutura passa do piso.
  - Geometria neutra do bracket (k = 1,25; m = 1,0 e 1,5; N = 5 e 7; os dois lados somados, sem sinal), gaps de abertura maiores que 1, 1,25 e 1,5 ATR e dias com range maior que stop + alvo.
- **Tentativas escondidas**: nenhuma no sentido de resultado; nenhuma variante teve P&L, acerto ou retorno por lado calculado. Por transparência: 3 faixas × 3 N × 2 modos (e a variante +1 em 2 faixas) foram olhados **só em contagem de eventos**, e 4 brackets só na geometria neutra. O dataset tem 10 tentativas registradas (020 e 021); esta proposta soma 4.

Relatório: reports/20261218-235239_falso_rompimento_diario_10d_BBAS3_D1
