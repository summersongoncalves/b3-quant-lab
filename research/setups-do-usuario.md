# Setups do usuário (fila para testar)

Ideias trazidas pelo usuário, anotadas antes de virar hipótese. Quando as dúvidas forem respondidas, cada uma vira um arquivo em `research/hypotheses/` e passa pelo ciclo normal (implementador → validador).

---

## S1 · Médias 9 e 21 + recuo à VWAP depois das 10:30
- Anotado em: 2026-11-10
- Ativos: mini índice (`WIN$N`) e mini dólar (`WDO$N`)
- Modo: day trade
- Estado: **testado em 2026-12-17 (`quantlab study-s1`): negativo nos 4 testes, depois do custo e antes dele.** Relatório em `reports/estudos/20261217-123611_setup_s1/`. Holdout do S1 (a partir de 04/09/2026, 1 min) não usado.

### Como o usuário descreveu
> usar médias móveis de 9 e 21 períodos, no mini índice e mini dólar, após a abertura se houver uma tendência e um recuo após as 10:30 para a VWAP, então entrar na direção do mercado pra onde as médias apontam, no caso se a tendência for de alta as médias têm que começar a apontar pra cima e no caso de tendência de baixa, as médias apontarem pra baixo

### Leitura inicial (a confirmar)
1. Da abertura até 10:30, o mercado forma uma tendência (de alta ou de baixa).
2. Depois das 10:30, o preço recua até a VWAP (preço médio do dia ponderado pelo volume).
3. Entrada quando as médias de 9 e 21 períodos voltam a apontar (inclinar) na direção da tendência:
   - alta → médias virando para cima → compra;
   - baixa → médias virando para baixo → venda.

### Dúvidas para fechar a regra
1. **Tempo gráfico:** barras de 5 minutos?
2. **Médias:** simples (MMS) ou exponenciais (MME)?
3. **"Tendência após a abertura":** como reconhecer? Ex.: às 10:30 o preço está acima da VWAP e a MM9 acima da MM21 (alta)?
4. **"Recuo para a VWAP":** precisa tocar a VWAP, ou basta chegar perto (quantos pontos)?
5. **"Médias apontando":** as duas médias subindo em relação à barra anterior, só a MM9, ou o cruzamento da MM9 sobre a MM21?
6. **Saída:** onde fica o stop (abaixo da VWAP? da mínima do recuo?), tem alvo, ou zera no fim do dia?
7. **Limites:** uma entrada por dia? Até que horário pode entrar?

### Respostas do usuário (2026-12-17)
1. **Tempo gráfico:** testar em 1 min **e** em 5 min.
2. **Médias:** exponenciais (MME 9 e MME 21).
3. **Tendência de alta:** preço acima das duas médias, acima da VWAP **e** acima do preço de abertura do dia. Baixa = o inverso.
4. **Entrada:** quando o preço chega na VWAP.
5. **Médias apontando:** as duas médias inclinadas na direção da tendência; o cruzamento não conta. Na alta, os candles anteriores precisam estar acima da média.
6. **Saída:** stop de 150 pts no WIN e 2 pts no WDO; alvo igual ao stop (1:1).
7. **Horário:** entradas o dia todo. Relatório separado por manhã × tarde, para ver qual período acerta mais.

### Regra final (confirmada pelo usuário em 2026-12-17)
1. **Tendência de alta (arma a compra):** 3 candles seguidos fecham acima da MME9, da MME21, da VWAP do dia e do preço de abertura do dia. Baixa = o inverso. Depois de armar, espera o recuo.
2. **Médias apontando:** no candle anterior ao toque, MME9 e MME21 maiores que no candle de antes (menores, na baixa). Cruzamento não conta.
3. **Entrada:** ordem limitada na VWAP do candle anterior. Conta como executada só se o preço passar 1 tick além dela (não basta encostar). Se o candle abrir além da VWAP, entra na abertura.
4. **Stop e alvo:** WIN 150 pts, WDO 2 pts, alvo = stop, medidos a partir do preço de entrada.
5. **Ordem dentro do candle:** a saída é sempre verificada nos candles de 1 min (no teste de 5 min também). Se um candle de 1 min bate stop e alvo, conta stop. No minuto da entrada, só o stop conta.
6. **Uma operação por vez.** Depois de sair, só entra de novo se a tendência for confirmada outra vez (3 novos candles) e o preço voltar à VWAP. Zera no último candle do pregão.
7. **Manhã** = entrada até 12:59, **tarde** = 13:00 em diante.
8. **Custo:** sem corretagem (Clear). Emolumentos B3 ~R$0,25/contrato/ponta no WIN e ~R$1,20 no WDO (aproximado; confirmar com nota de corretagem). Entrada e alvo são ordens limitadas, sem deslizamento; stop e saída no fim do dia deslizam 1 tick.

### Contas de empate (com o custo acima)
- WIN: ganha 147,5 pts, perde 157,5 pts → precisa acertar **52%**.
- WDO: ganha 1,76 pt, perde 2,74 pts → precisa acertar **61%**.

### Relação com o que já foi testado
- **015** (recuo à VWAP a favor da tendência da semana, no WDO) é parecida, mas lá a tendência vinha dos 5 pregões anteriores, e não da manhã. Foi **rejeitada**.
- **001** e **007** usam a direção da manhã para decidir o lado.

## S2: compra no reteste do fundo, venda na resistência (ações, 5 min)

**Origem:** operação real do usuário em BBAS3 em 2026-12-17: comprou 300 ações a ~15,30 no reteste do fundo das 11:20 e vendeu a ~15,43–15,47 perto da resistência (+R$40).

### Regra testada (fixada antes de rodar, ver `src/quantlab/research/level_study.py`)
1. **Fundo marcado:** candle com mínima menor que a dos 2 candles antes e dos 2 depois (só existe depois que esses 2 fecham).
2. **Arma:** o preço precisa subir pelo menos 2× o stop acima do fundo.
3. **Entrada:** ordem limitada 1 centavo acima do fundo, executada quando o preço chega no fundo.
4. **Stop:** 0,3% abaixo do fundo, com 1 centavo de deslizamento.
5. **Alvo:** o topo entre o fundo e a volta, menos 1 centavo.
6. **Horário:** entradas das 10:30 até 1 h antes do fechamento; zera no último candle.
7. **Variantes registradas:** venda na resistência (espelho), "confirmação" (candle verde no nível e entrada no candle seguinte) e mínima/máxima do dia anterior como nível.
8. **Base:** 10 ações líquidas, mai/2022 → jan/2026; holdout trancado.

### Resultado: testado em 2026-12-17, negativo
- **Compra no fundo:** 6.631 operações, acerto 31%, **−0,14% por operação** líquido, t −12,7. Negativo em todos os anos, todas as ações, manhã e tarde.
- **Comparação com entrada aleatória** (mesmo stop e alvo): acerto 36%, −0,09%. O nível não ajudou; ficou até pior. Parte disso é que a ordem limitada só executa quando o preço está caindo contra a operação.
- **Venda na resistência, confirmação e dia anterior:** todas negativas.
- **No dia 17/12 a regra fez diferente do usuário:** comprou no mesmo ponto (15,30), mas o alvo dela era o topo do dia (15,56), não a resistência mais próxima. O preço foi até 15,49, voltou e bateu o stop (15,24) às 16:00. O que fez a operação do usuário dar certo foi realizar o lucro antes; a regra testada não fazia isso.
- **Ainda não testado:** alvo na resistência mais próxima ou alvo = stop. Só seria um teste novo, a registrar antes de rodar.

### Segunda rodada: alvo mais perto (registrada e testada em 2026-12-17, negativa)
Mesma entrada e stop; só o alvo muda.
- **Alvo na resistência mais próxima** (último topo marcado depois do fundo, acima da entrada): 6.703 compras, acerto 33%, **−0,13% por operação**, t −13,2. Contra entrada aleatória: 38%, −0,09%. Na maioria das vezes o topo marcado mais próximo é o próprio topo do recuo, então o alvo médio só caiu de 0,82% para 0,72%.
- **Alvo = stop (1:1)**: 7.360 compras, acerto 45%, **−0,11%**, t −14,7. Contra entrada aleatória: 48%, −0,08%. Para empatar precisaria de ~55%.
- Venda na resistência (espelho): igual, negativa.
- **Conclusão:** em todos os alvos, comprar no fundo acerta 3 a 5 pontos percentuais **menos** que entrar em hora sorteada. O toque no suporte indica levemente que o preço vai continuar caindo, não que vai voltar. Mesmo invertendo (vender no toque), o efeito bruto (~0,04%) é menor que o custo (~0,08%).
- Relatório: `reports/estudos/20261217-205707_suporte_resistencia_alvos/` (`quantlab study-s2 --alvos`).

### Terceira rodada: ciclo com alvo fixo (19/12/2026, hipótese 023, rejeitada)
- Entrada por confirmação (fechou acima do fundo com volume menor, compra a mercado na abertura seguinte) e alvo = fração do recuo. Sharpe OOS −3,09; bruto ~0 nas 4 combinações.
- A confirmação acabou com a seleção adversa da limitada, mas não criou vantagem. Em M5 o alvo (~0,5–0,7%) é pequeno demais contra o custo (~0,14%).
- Família esgotada em BBAS3 M5. Em aberto: filtro de dia de alta, ou M15/M30. Resumo: `reports/ciclos/20261219-0040_BBAS3_M5_S2.md`.

## S3: o "volumão" (setup visual de um amigo, WIN/WDO 1 min)

**Origem:** arquivo `OK.psf` (indicador SmartBar do Profit) e 2 vídeos curtos da tela dele, de 21 e 22/12/2026.

### Coloração (lida do arquivo e conferida nos dois vídeos)
Volume do candle ÷ média de volume de 60 candles: vermelha ≥ 350%, laranja ≥ 250%, amarela ≥ 150%, branca ≥ 50%, azul abaixo disso.

### Regras testadas (fixadas antes de rodar, ver `src/quantlab/research/setup_s3.py`)
1. **Volumão** = laranja ou vermelho.
2. **Fim do movimento:** um volumão começa a queda, outro aparece na nova mínima pelo menos 10 candles depois → compra (espelho para venda).
3. **Absorção:** volumão com pavio de pelo menos metade do candle → entra a favor do pavio.
4. **Absorção + toque:** mesmo candle, mas espera o preço se afastar um candle inteiro e voltar à ponta oposta ao pavio.
5. **Stop** 1 tick além do extremo do volumão; **alvo** 1x ou 2x o risco. O amigo não disse stop nem alvo: escolha nossa.

### Resultado: testado em 2026-12-27, sem vantagem depois do custo
WIN 1 min, 136 dias, alvo 1x o risco, líquido:
- Fim do movimento: 828 operações, acerto 49%, −11,7 pts (aleatório −14,2).
- Absorção: 602 operações, acerto 49%, −18,2 pts (aleatório −20,3).
- Absorção + toque: 187 operações, acerto 50%, +7,7 pts, t 0,5 (indistinguível de zero).
- WDO 1 min: as três negativas; a "absorção + toque" fica perto do zero (−0,17 pt; aleatório −0,96).
- **Única pista:** na "absorção + toque" sem stop nem alvo, o preço anda a favor em 30 min no WIN (+56 pts, t 1,8) e no WDO (+0,66 pt, t 1,7), antes de taxas e da saída. Em 5 min (3 anos) não se repetiu: WIN +12,7 (t 0,8), WDO −0,69.
- **Não testado:** as médias dele (períodos desconhecidos), a zona exata que ele marca e o filtro visual que ele usa para ficar de fora.

### Correções de medição feitas depois da primeira rodada (regras iguais)
- Em 1 min o stop é menor que muitos candles; as saídas passaram a seguir os preços por segundo.
- 17/06 (WIN) e 29/05 (WDO) saíram: segundos e candles vinham de contratos diferentes.

Relatório: `reports/estudos/20261227-135823_setup_s3/` (`quantlab study-s3`).

## S4: defesa na VWAP ancorada no volumão (WIN)

**Origem:** ideia do usuário em 2026-12-27, a partir do S3. Sem médias móveis; amarelo não conta como volumão.

### Regra testada (fixada antes de rodar, ver `src/quantlab/research/setup_s4.py`)
1. **Volumão:** candle laranja ou vermelho. A VWAP nasce nele; um volumão novo substitui o anterior.
2. **Reteste:** primeiro candle que toca a VWAP com entrada pelo menos 10 min depois do volumão e nunca antes das 10h.
3. **Segurou:** o candle fecha do lado de onde veio. Entra na abertura do seguinte. Se não segurar, aquele volumão é descartado.
4. **Stop:** 1 tick além do pavio do volumão. **Alvo:** 1:1 e 2:1, em simulações separadas.

### Resultado: testado em 2026-12-27, sem vantagem comprovada
- **WIN 1 min (teste principal, 136 dias):** 1:1 = 352 operações, acerto 51%, +7,7 pts líquidos, t −0,5. 2:1 = 312 operações, acerto 36%, +9,0 pts, t 0,3. Medido em risco, os dois ficam levemente negativos (−0,03R e −0,02R).
- **Defesa:** a VWAP do volumão segurou 51% dos retestes; a de um candle comum, 55%. Em 1 min não há sinal de defesa extra.
- **WIN 5 min (réplica, 704 dias):** 1:1 = −6,7 pts. 2:1 = 1.091 operações, acerto 38%, +15,5 pts, t 2,2, melhor que hora sorteada em 92% dos sorteios (em pontos). Mas o ganho vem todo de 2025 (+60,9 pts); 2023 (−7,0) e 2024 (−18,3) perdem.
- Em 5 min os 10 minutos são só 2 candles, e a comparação com candle comum fica fraca, porque os horários não coincidem.
- **Em aberto:** o 2:1 em 5 min é a única pista. Repetir sem mudar a regra, nunca escolhendo recorte por este resultado.

Relatório: `reports/estudos/20261227-163258_setup_s4/` (`quantlab study-s4`).

### Segunda rodada: sem entrada depois das 16:00 (27/12/2026, melhora, mas não comprova)
- Pedido do usuário depois de ver o primeiro resultado e 2 dias de exemplo. 16:00 em ponto ainda vale; posição aberta segue até alvo, stop ou fim do dia.
- **WIN 1 min:** 1:1 = 275 operações, acerto 53%, +24,0 pts (antes +7,7), t 0,3. 2:1 = 247 operações, acerto 36%, +27,6 pts (antes +9,0), t 0,5.
- **O que saiu:** no 1:1, 77 operações depois das 16h, acerto 43%, −50,6 pts em média.
- **WIN 5 min:** quase igual, porque só 17 a 20 operações eram depois das 16h. 1:1 = −5,6 pts; 2:1 = +17,1 pts, t 2,3, ainda dependente de 2025 (2023 −14,4; 2024 −12,6; 2025 +63,5).
- **Cuidado:** o limite foi escolhido com o resultado já visto, então os mesmos dados não servem para confirmá-lo. Só dados novos (ou o holdout, uma única vez) servem.

Relatório: `reports/estudos/20261227-165829_setup_s4/` (`quantlab study-s4`; a primeira rodada sai com `--sem-limite`).

### Terceira rodada: só a favor da direção do dia (27/12/2026, critério não atingido)
- Compra só com o preço acima da abertura do dia, venda só abaixo, medido no fechamento do candle que segurou. Mantém o limite das 16:00.
- **Critério fixado antes:** "a favor" ganhar de "contra" nos 2 gráficos e 2 alvos (atingido, por operação) **e** t ≥ 2 no total diário do 5 min 2:1 (**não atingido: 0,8**).

| Gráfico | Alvo | Sem filtro | A favor | Contra | t do "a favor" (total diário) |
|---|---|---|---|---|---|
| 1 min | 1:1 | +24,0 | +22,7 | +19,4 | 0,6 |
| 1 min | 2:1 | +27,6 | +76,7 | −4,8 | 1,5 |
| 5 min | 1:1 | −5,6 | −0,6 | −31,8 | 0,0 |
| 5 min | 2:1 | +17,1 | +17,3 | −31,7 | 0,8 |

- Operar contra o dia é pior, mas operar a favor não cria vantagem no histórico longo. No 5 min 2:1, 2023 (−42,5) e 2024 (−12,9) seguem negativos, e sem os 5 melhores dias sobra quase nada (448 pts em 704 dias).
- **Correção:** o t de 2,2 e 2,3 citado nas rodadas anteriores (5 min 2:1) usa a média das operações do dia. Pelo total diário é ~1,0.
- **Decisão sugerida:** parar de ajustar o S4 nestes dados.

Relatório: `reports/estudos/20261227-170710_setup_s4/` (`quantlab study-s4 --direcao favor`).

### Quarta rodada: stop fixo de 100 pontos e alvo de 400 (27/12/2026, negativa)
- Pedido do usuário, como último parâmetro. Entradas iguais às da segunda rodada (10:00 às 16:00, sem filtro de direção); só a saída muda.
- **WIN 1 min (136 dias):** 287 operações, acerto 20%, −10,9 pts, total −3.122 pts, t −0,8. Para empatar precisaria de ~22%. Maior sequência de perdas: 27.
- **WIN 5 min (704 dias):** 1.609 operações, acerto 18%, −14,7 pts, total −23.618 pts, t −2,9. Negativo em todos os anos.
- Igual a entrar em hora sorteada com o mesmo stop e alvo (−14,5 em 1 min; −11,8 em 5 min).
- **Motivo provável:** o candle de 1 min mediano entre 10h e 16h tem 105 pontos, então o stop de 100 cabe na oscilação normal de um único candle.
- Só a favor da direção do dia também perde: −12,0 em 1 min e −11,5 em 5 min.

Relatório: `reports/estudos/20261227-174426_setup_s4/` (`quantlab study-s4 --stop 100 --alvo 400`).

### Versão mantida (decisão do usuário, 27/12/2026)
Stop além do pavio do volumão, alvos 1:1 e 2:1 em separado, entradas das 10:00 às 16:00, sem filtro de direção do dia (segunda rodada). É o padrão de `quantlab study-s4`. O stop fixo de 100 com alvo de 400 foi descartado. Regra congelada até a conversa com o amigo.

## S5: Padrão V com reteste de até 90% (WIN)

Vem do e-book "Padrão V - Herói ou Vilão", enviado pelo amigo. Ele não tem regra fixa para o fundo anterior, o tempo ou o alvo. O usuário pediu para rodar com a nossa definição antes da avaliação dos 12 desenhos.

### Regra testada (fixada em 27/12/2026 antes de rodar, ver `padrao_v.py` e `setup_s5.py`)
1. O preço perde o fundo anterior, volta e fecha acima dele. Perna mínima de 6 candles médios.
2. Recua entre um terço e 90% da segunda perna e volta a subir meia perna: compra na abertura seguinte. Venda é o espelho.
3. Stop 1 tick além da ponta do V. Alvos 1:1 e 2:1 separados. Entradas das 10:00 às 16:00, zera no fim do dia.
4. **Aprovado:** líquido positivo em 1 e 5 min, t ≥ 2 (total diário) em pelo menos um e melhor que 95% dos sorteios em pelo menos um. **Reprovado:** líquido ≤ 0 em qualquer um dos dois. Senão, inconclusivo.

### Resultado: testado em 27/12/2026, sem vantagem comprovada
- **WIN 1 min (136 dias):** 1:1 com 125 operações, acerto 47%, −38,2 pts, t −0,5. 2:1 com 116 operações, acerto 49%, +120,1 pts, t 1,2; hora sorteada +27,8, superada em 83% dos sorteios.
- **WIN 5 min (704 dias):** 1:1 com 160 operações, +52,0 pts, t 0,9. 2:1 com 160 operações, +39,9 pts, t 0,7.
- **Veredito pelo critério:** 1:1 reprovado, 2:1 inconclusivo.
- **Concentração:** no 1 min 2:1, sem os 5 melhores dias o total cai de 13.935 para 1.062 pts.
- **Volumão na ponta não ajuda de forma consistente:** melhor em 1 min, pior em 5 min.
- **Checagem extra (decidida depois de ver que 158 dos 160 Vs de 5 min levam dois dias ou mais):** Vs de 5 min com o mesmo tamanho em pontos dos de 1 min (perna de 2,69 candles, razão entre os candles médios). 1:1: 503 operações, −29,8 pts, t −1,2. 2:1: 481 operações, acerto 43%, **−53,7 pts**, t −1,9, negativo em 2023, 2024 e 2025. O ganho do 1 min 2:1 não se repete.
- O amigo ainda vai avaliar os 12 desenhos. Sem mudança de parâmetro até lá.

Relatório: `reports/estudos/20261227-191639_setup_s5/` (`quantlab study-s5`).

## S6: reteste da faixa dos primeiros 15 minutos (vídeo da Aegis Traders, WIN e WDO)

Fonte: https://www.tiktok.com/@aegistraders/video/7720323109751901460. O vídeo não mostra resultado.

### Regra testada (fixada em 27/12/2026 antes de rodar, ver `setup_s6.py`)
1. **Do vídeo:** marca máxima e mínima de 09:00 a 09:15; não entra no rompimento; entra quando o preço volta para testar; stop do outro lado; alvo de 2x a faixa.
2. **Nossa parte:** romper = um candle fechar fora da faixa; ordem limitada na borda rompida, executada só se o preço passar 1 tick; uma operação por dia; sem entrada na última hora; zera no fim do dia.
3. O vídeo manda ficar fora se a faixa for maior que o stop aceito, mas não dá número. Sem filtro no teste principal; faixa pequena e grande aparecem como recorte.
4. **Aprovado:** 5 min com líquido > 0, t ≥ 2, melhor que 95% dos sorteios e 1 min também positivo. **Reprovado:** 5 min com líquido ≤ 0. Senão, inconclusivo.

### Resultado: testado em 27/12/2026, sem vantagem
- **WIN 5 min (704 dias):** 647 operações, acerto 38%, +2,0 pts por operação, t 0,1. Hora sorteada −1,8, superada em 57% dos sorteios. Total +1.288 pts (R$ 258); sem os 5 melhores dias, −13.300. 2023, 2024 e 2025 negativos.
- **WIN 1 min (136 dias):** 130 operações, acerto 42%, +18,7 pts, t 0,2.
- **WDO 5 min (697 dias):** 619 operações, acerto 40%, −0,78 pt, t −0,9, total −485 pts (−R$ 4.851).
- **WDO 1 min (121 dias):** 111 operações, acerto 32%, −2,5 pts, t −1,4.
- **Veredito pelo critério:** WIN inconclusivo (na prática, zero), WDO reprovado.
- Faixa pequena ou grande não muda a conclusão: nenhum recorte de tamanho chega a t 2 positivo.
- Correção de medição depois da primeira rodada: o filtro exigia candle às 09:00 em ponto e perdia metade dos dias do WIN 1 min (leilão até 09:03). Regras iguais; os outros três resultados não mudaram.

Relatório: `reports/estudos/20261227-195617_setup_s6/` (`quantlab study-s6`).

## S7: inside bar no recuo da tendência (vídeo de Fabrício Lorenz, WIN e WDO)

Fonte: https://www.tiktok.com/@lorenzfabricio/video/7714473282229013766. O vídeo não dá ativo, tempo gráfico nem resultado.

### Regra testada (fixada em 27/12/2026 antes de ver resultado, ver `setup_s7.py`)
1. **Do vídeo:** preço acima da média de 21, zigue-zague ascendente, estocástico abaixo de 25 e inside bar. Compra na superação da máxima do inside bar, stop abaixo da mínima, alvo de 2x o risco.
2. **Problema:** ao pé da letra são 4 compras em 3 anos no WIN 5 min. Leitura principal: média de 21 subindo no lugar de "preço acima da média". Média simples, estocástico lento 14,3, topos e fundos com 2 candles de cada lado.
3. **Nossa parte:** espelho para venda; ordem morre se a mínima perder antes; sem entrada na última hora; zera no fim do dia.
4. **Reprovado:** 5 min com líquido ≤ 0 até na conta otimista. **Aprovado:** conta pessimista com líquido > 0, t ≥ 2, melhor que 95% dos sorteios e 1 min positivo. Senão, inconclusivo.

### Resultado: testado em 27/12/2026, reprovado nos dois
- **WIN 5 min (704 dias):** 102 operações, acerto 28%, −27,2 pts por operação, t −1,3, total −2.775 pts (−R$ 555). Otimista: −11,7 pts. Só compras: 58 operações, acerto 22%, −61,7 pts. Hora sorteada: −10,0.
- **WIN 1 min (136 dias):** 85 operações, acerto 29%, −17,7 pts, t −0,9.
- **WDO 5 min (697 dias):** 72 operações, acerto 18%, −3,0 pts, t −3,1, total −219 pts (−R$ 2.188). Otimista: −2,5 pts.
- **WDO 1 min (121 dias):** 31 operações, acerto 19%, −2,0 pts, t −2,4.
- **Mais amostra, mesma conclusão:** sem o zigue-zague, 318 operações no WIN 5 min com −31,9 pts (t −3,0) e 233 no WDO com −2,6 pts (t −5,0).
- **O contexto não ajudou:** no 5 min, inside bar sem nenhum filtro perdeu menos por operação (−15,7 no WIN e −1,7 no WDO).
- **Limite:** vale para day trade no mini índice e no mini dólar. Swing em ações no diário não foi testado.

Relatório: `reports/estudos/20261227-203544_setup_s7/` (`quantlab study-s7`).

## E-books Range e Spike (RaioX Preditivo), lidos em 27/12/2026
- **Range:** dois setups descritos sem números: seguir o rompimento da lateralização, de preferência com volumão; ou entrar quando o preço volta à região do range, de preferência com pouco volume. Não define duração, largura, stop nem alvo. Candidato a S8, ainda não testado.
- **Spike:** conceito (movimento forte depois de absorção). Sem regra de entrada.

## S7 em 10 e 15 minutos (segunda rodada, 27/12/2026)
Mesma regra, a pedido do usuário depois do primeiro resultado. Candles montados a partir dos de 5 min. São o 3º e o 4º tempo gráfico testados.

| | Operações | Acerto | Líquido por operação | t | Total | Veredito |
|---|---|---|---|---|---|---|
| WIN 10 min | 52 | 31% | −22,8 pts | −0,5 | −R$ 237 | reprovado |
| WIN 15 min | 30 | 23% | −73,7 pts | −1,5 | −R$ 442 | reprovado |
| WDO 10 min | 38 | 34% | −0,3 pt | −0,2 | −R$ 116 | inconclusivo |
| WDO 15 min | 25 | 24% | −2,1 pts | −1,0 | −R$ 520 | inconclusivo |

- "Inconclusivo" só porque a conta otimista fica acima de zero (+1,3 e +0,2 pt). A conta principal é negativa nos quatro.
- O melhor número é WDO 15 min sem zigue-zague: 84 operações, +0,7 pt, t 0,5. Longe de 2 e escolhido entre muitos.

Relatório: `reports/estudos/20261227-204735_setup_s7/` (`quantlab study-s7 --longer`).

## S8: PPI V com range e com teste de pouco volume (WIN e WDO)

Fontes: e-book "Padrão V" e quatro aulas enviadas pelo amigo em 27/12/2026 (YouTube 3mYwG_1-yeI, 2czEbn7f_hU, tis5h_dUNoE, xQnMpIa0wQ4). As aulas chamam o V de "mola de fundo" e dizem que o teste depois dele precisa vir com volume baixo.

### Regra testada (fixada em 27/12/2026 antes de ver resultado, ver `setup_s8.py`)
1. **V + range:** depois do V, ao menos 20 minutos no mesmo dia sem devolver mais da metade da segunda perna; entra quando um candle fecha fora do range. Stop do outro lado do range.
2. **V + teste com pouco volume:** sinais do S5 em que o volume médio do teste, dividido pelo da queda que formou o V, fica na metade de baixo. A metade de cima é o controle. Stop na ponta do V.
3. Alvos 1:1 e 2:1, espelho para venda, entradas das 10:00 às 16:00. Principal em 5 min (cerca de 3 anos, pernas do mesmo tamanho em pontos do 1 min); 1 min é a conferência.
4. **Reprovado:** 5 min com líquido ≤ 0. **Aprovado:** 5 min com líquido > 0, t ≥ 2, melhor que 95% dos sorteios e 1 min positivo. Senão, inconclusivo.

### Resultado: testado em 27/12/2026, nada aprovado
Líquido em pontos por operação, com t pelo total diário.

| | WIN 5 min | WIN 1 min | WDO 5 min | WDO 1 min |
|---|---|---|---|---|
| V + range, 1:1 | +10,2 (t 0,5; 381 ops) | −34,4 (88) | −0,11 (t −0,1; 361) | −0,84 (53) |
| V + range, 2:1 | −15,5 (t −0,6; 373) | −1,2 (88) | −0,43 (t −0,5; 357) | −0,75 (52) |
| Teste com pouco volume, 1:1 | −7,9 (t −0,3; 288) | −44,9 (80) | +0,12 (t 0,1; 301) | −0,91 (63) |
| Teste com pouco volume, 2:1 | −29,8 (t −1,0; 284) | +76,3 (75) | +0,47 (t 0,4; 291) | −2,85 (59) |
| Controle: muito volume, 1:1 | −43,7 | −13,6 | −2,78 (t −2,3) | +0,13 |
| Controle: muito volume, 2:1 | −56,9 | +77,7 | −2,19 (t −1,6) | +2,20 |

- **Vereditos:** inconclusivo em WIN range 1:1 e WDO pouco volume (1:1 e 2:1). Os outros cinco, reprovados.
- **Volume baixo no teste:** em 5 min, pouco volume perdeu menos que muito volume nos dois ativos e alvos. Em 1 min não se repetiu.
- **Pista (recorte, não veredito):** WIN 5 min, range rompido com volumão (≥ 250%), alvo 1:1: 58 operações, acerto 62%, +151,6 pts, t 2,2, positivo em 2023, 2024 e 2025, total +8.790 pts e +4.378 sem as 5 melhores operações. No WIN 1 min, 17 operações com +122,5 pts, mas negativo sem as 5 melhores. No WDO não aparece (+1,2 e −1,1 pt). É um entre dezenas de recortes: só vale se se repetir em dados novos, com a regra congelada.

Relatório: `reports/estudos/20261227-205845_setup_s8/` (`quantlab study-s8`).

### O que as quatro aulas dizem
- **Spread de barra:** volume alto com corpo de candle pequeno é esforço sem resultado, sinal de possível virada. Parente da 019 (rejeitada), que testou o caso oposto no WDO: volume alto com barra grande.
- **Teste de oferta:** depois da mola, teste com volume baixo e então subida com volume alto. Subida com volume baixo é sinal de fraqueza.
- **Euforia máxima e mola:** volume extremo no fim do movimento (próximo do S3, volumão) e rompimento falso de topo ou fundo (o próprio V).
- **Os agentes do mercado:** conceito, sem regra.
- Nenhuma dá número para volume, stop ou alvo, nem estatística. Prometem os stops nos vídeos de estudo de caso, que não recebemos.

## S9: PPI V com a regra do curso (mola / armadilha, WIN e WDO)

O S5 e o S8 usavam a nossa definição do V. Em 27/12/2026 o usuário pediu para achar o padrão que os autores usam. As aulas do amigo fazem parte de um curso no mesmo canal; a regra saiu das aulas 10, 11, 13 e da aula prática 22 (YouTube MWPF2KUmMQg), e das figuras do e-book.

### De onde veio cada parte
- **Gráfico de 1 minuto, perna que gira com 15 ticks** (padrão da ferramenta; eles também usam 5 e 10): aula 22, 3h26 e 3h34.
- **Conferência:** refizemos os candles da figura de 14/03/2018 do e-book. Girar com 75 pontos no fechamento repete 97% das cores do histograma deles, com as mesmas 19 viradas. O candle médio era de 55,7 pontos: a perna vale 1,35 candle médio, e é essa razão que levamos para hoje e para o dólar. A nossa perna anterior (6 candles) era mais de 4 vezes maior.
- **Pouco volume:** a perna que passa do extremo tem 50% a 70% menos volume (aula 11, 10m50). Os exemplos da aula 13 têm 73% e 75% menos.
- **Entrada na volta:** compra quando fecha de novo acima da linha do fundo perdido; stop abaixo da ponta; alvo no fundo da perna anterior (aula 22, 2h53).
- **Teste de oferta:** depois da armadilha, uma perna de queda com menos volume que a anterior vira para cima (aula 22, 4h38). Devolve até 90% (e-book).
- **Nosso, porque eles não dão número:** olhar as 3 pernas anteriores, teste mínimo de 1/3, voltar antes de outra perna de queda, mesmo dia, 10:00 às 16:00, alvo da aula só se pagar ao menos 1:1.
- **O detector achou 4 dos 5 Vs desenhados no e-book** (ponta a até 2 candles). O que falta nasce de um salto de abertura. Só a figura de 14/03 mostra volume; nas outras conferimos apenas a forma.

### Resultado: testado em 27/12/2026, nada aprovado
Líquido em pontos por operação. Principal em 1 min; 5 min é a réplica.

| | WIN 1 min | WIN 5 min | WDO 1 min | WDO 5 min |
|---|---|---|---|---|
| Entrada na volta, alvo da aula | −20,7 (481 ops; t −1,8) | −30,3 (t −2,3) | −1,09 (258; t −3,1) | −1,35 (t −2,6) |
| Entrada na volta, 1:1 | −10,8 (595; t −1,5) | −23,2 (t −2,5) | −1,15 (432; t −5,9) | −1,02 (t −2,8) |
| Entrada na volta, 2:1 | +1,3 (581; t 0,1) | −39,6 (t −3,5) | −1,09 (405; t −3,8) | −1,42 (t −3,2) |
| Teste de oferta, 1:1 | +70,0 (91; t 1,0) | −49,7 (76) | −0,02 (77) | −3,31 (77; t −1,8) |
| Teste de oferta, 2:1 | +59,6 (88; t 0,6) | −26,4 (76) | +0,12 (74) | −2,47 (77) |

- **Vereditos:** inconclusivo em WIN volta 2:1, WIN teste 1:1 e 2:1 e WDO teste 2:1. Os outros seis, reprovados.
- **Volume:** romper com pouco volume não foi melhor que romper com muito (controle) de forma consistente. No 5 min foi pior nos dois ativos e nos três alvos.
- **Teste de oferta no WIN 1 min, 1:1:** o melhor número (+R$ 1.274, melhor que 95% dos sorteios), mas sem as 5 melhores operações sobra +400 pts e em 5 min perde.
- **Frequência em 1 min:** entrada na volta, 18 a 22 por semana no WIN e 11 a 18 no WDO; teste de oferta, cerca de 3 por semana em cada.

Relatório: `reports/estudos/20261227-231644_setup_s9/` (`quantlab study-s9`).
