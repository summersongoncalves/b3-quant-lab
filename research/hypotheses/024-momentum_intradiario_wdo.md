# 024 · Replicação da 001 no mini dólar: o movimento do dia continua até o fechamento
- Dataset: WDO$N M5
- Modo: daytrade
- Estilo: momentum
- Estado: REJEITADA

## Padrão
O mesmo da 001: quando o preço anda bastante da abertura até um horário fixo, o resto do dia tende a seguir a mesma direção. Se for um efeito real de mercado, e não sorte no WIN, deve aparecer também no dólar.

## Regras
Módulo `momentum_intradiario`, **sem nenhuma mudança**: mesma regra, mesma grade de 9 combinações (`signal_time` 12h, 14h, 16h × `k` 0, 0,5, 1), mesmo walk-forward (80 dias de treino, 20 de teste). Custos do WDO: 1 tick de deslizamento e R$ 1,20 por ponta.

## Critério (escrito em 27/12/2026, antes de rodar)
1. **Replica** se passar nos critérios automáticos do projeto, exceto o Deflated Sharpe, e o Sharpe continuar positivo sem os 5 melhores dias.
2. **Aprovada** só se o Deflated Sharpe também passar (≥ 95%).
3. **Não replica** se o Sharpe fora da amostra for ≤ 0. Nesse caso não haverá ajuste de horário, filtro ou stop para tentar salvar.
4. Resultado positivo mas abaixo do item 1 é inconclusivo, não vitória.

## Expectativa
Baixa a média. A 007, parente da 001, falhou no WDO (Sharpe −1,17), e a versão dela sem stop nem alvo também ficou negativa (−0,49). Esse resultado já era conhecido antes deste teste.

## Origem
Sugestão nº 5 do validador da 001 ("validar em outro ativo sem nova exploração"). Nada foi olhado nos dados do WDO para esta hipótese.

## Resultado (27/12/2026)
**Não replica** (item 3 do critério). Fora da amostra, 01/08/2023 a 05/02/2026: 428 operações, acerto 45%, Sharpe −0,77, −R$ 5.662 com 1 contrato. Os quatro anos são negativos. Antes dos custos o resultado é praticamente zero (Sharpe −0,05, −R$ 355), então o problema não é só custo. Na grade, só 1 das 9 combinações fica positiva (12h, k=1: 0,08).

Exemplos com entrada e saída em `exemplos_operacoes.png` (3 ganhos e 3 perdas sorteados, proporção que não é a real).

Relatório: reports/20261227-190730_momentum_intradiario_WDO_N_M5
