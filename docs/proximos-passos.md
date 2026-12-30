# Próximos passos

Sugestões de uma revisão do repositório feita em 30/12/2026, por leitura de código e relatórios. Nenhum teste foi rodado de novo. São sugestões, não decisões: confirme com o usuário antes de executar cada item.

## Diagnóstico
- O método é bom: sinal no fechamento e execução na abertura seguinte, custos, walk-forward, holdout congelado e critérios escritos antes.
- Resultado: 25 validações no pipeline (18 `REJECTED`, 7 `PROMISING`, 0 `HOLDOUT_CANDIDATE`), 9 setups do usuário (S1 a S9) sem aprovação e 1 holdout reprovado (007).
- O gargalo não parece ser o jeito de testar, e sim as ideias: quase todas são padrões de preço e volume intradiário, a maior parte em WIN e WDO.

## Correções no laboratório
1. **Registrar os estudos S1 a S9 em `research/registry.jsonl`.**
   - Hoje só `research/pipeline.py` chama `registry.record`. Isso contraria a regra 3 do `CLAUDE.md` e deixa o Deflated Sharpe generoso demais.
   - Antes de implementar, decidir: como converter o resultado de cada estudo em Sharpe diário comparável, como separar por dataset (há estudos em 1 min e 5 min) e como incluir os antigos sem apagar nem alterar linhas existentes.
   - Contar também as variantes (alvos, filtros, rodadas) e as tentativas exploratórias que as hipóteses já declaram.
   - Os vereditos já publicados não mudam. O novo número de tentativas vale para as próximas avaliações.
2. **Calibrar os custos** em `backtest/instruments.py` com uma nota de corretagem real (WIN, WDO e ações). Não esperar que isso salve uma estratégia: a 007 perde no holdout mesmo com custo zero.
3. **Tratar 001, 006 e 007 como uma família só.** As três capturam em grande parte a direção do dia no WIN.
4. **Considerar o WIN M5 gasto.** O período de fev a dez/2026 já foi visto na 007, então não é mais teste limpo para as parentes dela. Teste limpo agora só com dados novos.

## Pesquisa
1. **Parar de procurar setups novos em WIN e WDO intradiário.**
2. **Se quiser continuar, congelar no máximo uma ou duas regras e acompanhar em simulação**, só com dados posteriores à data do congelamento.
   - Escrever antes: regra exata, critério de aprovação, número mínimo de operações e data de encerramento.
   - Não mexer na regra durante o acompanhamento. Se mexer, a contagem recomeça.
   - Candidatas a discutir: S4 na versão mantida (já congelada até a conversa com o amigo) e a pista do S8 (range rompido com volumão, WIN 5 min, alvo 1:1). As duas são pistas fracas, e a do S8 saiu de dezenas de recortes.
3. **Definir um ponto de parada** para a busca inteira, por data ou por número de testes.
4. **Não usar dinheiro real nem pagar teste de mesa proprietária** com base nos resultados atuais.

## Portfólio e conteúdo
1. **README:** a seção "Results so far" foi adicionada. Manter os números atualizados a cada ciclo.
2. **Incluir no README um gráfico** da 007, com a pesquisa e o holdout lado a lado, e uma captura do dashboard.
3. **Publicar o catálogo de setups testados** com regra, período, custo, resultado e veredito. A matéria-prima está em `research/setups-do-usuario.md`.
4. **Vídeo longo:** "Testei dezenas de setups com IA e nenhum passou", com a 007 como história central (ganhava na pesquisa, perdeu nos dados reservados).
5. **Entrevistas:** preparar em inglês uma explicação de 2 minutos sobre look-ahead, holdout e múltiplas tentativas, usando a 007 como exemplo.

## Ordem sugerida
1. Gráfico da 007 no README.
2. Registro dos estudos S1 a S9.
3. Catálogo e vídeo.
4. Calibração dos custos.
5. Simulação congelada, só se ainda houver interesse.
