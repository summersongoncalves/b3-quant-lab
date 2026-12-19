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
