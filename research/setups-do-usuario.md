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
