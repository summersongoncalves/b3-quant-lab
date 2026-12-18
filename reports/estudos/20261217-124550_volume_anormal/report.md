# Estudo de evento: candle de volume anormal (WIN e WDO, 5 min)

Gerado em 2026-12-17T12:45:50. Holdout não usado.

## Como ler
- **Volume anormal**: volume do candle ≥ 2× a mediana do MESMO horário nos 20 pregões anteriores.
- **Movimento**: pontos a favor da cor do candle (verde = compra, vermelho = venda), entrando na abertura do candle seguinte.
- **A favor da VWAP**: candle verde acima da VWAP ou vermelho abaixo dela.
- **t (dias)**: média de cada dia como uma observação; acima de ~2 em módulo começa a ser difícil ser acaso.
- Para valer a pena, a média precisa passar do **custo** (ida e volta, com deslizamento).

## WIN · 2023-04-25 → 2026-02-04 (678 dias) · custo 12.50 pts

Candles de volume anormal: **4.0 por dia**.

| Grupo | n | 15 min | 30 min | 60 min | acerto 30 min | t (dias) 30 min |
|---|---|---|---|---|---|---|
| todos os candles de volume anormal | 2.707 | -6.2 | -9.6 | -6.8 | 46% | -3.8 |
| candles normais (comparação) | 63.059 | -0.8 | +0.2 | +1.1 | 49% | +0.4 |
| intensidade 2-3x | 2.262 | -5.2 | -11.9 | -15.9 | 46% | -3.5 |
| intensidade 3-5x | 399 | -10.1 | +0.9 | +46.7 | 47% | -0.7 |
| intensidade 5x ou mais | 46 | -22.8 | +10.0 | -13.9 | 46% | -0.3 |
| a favor da VWAP | 1.922 | -9.3 | -7.2 | -2.0 | 46% | -4.2 |
| contra a VWAP | 785 | +1.3 | -15.6 | -19.0 | 48% | -0.6 |
| tocou máxima/mínima dos dias anteriores | 1.084 | -1.0 | -3.9 | +2.6 | 48% | -0.8 |
| longe dos níveis | 1.623 | -9.7 | -13.5 | -13.3 | 45% | -2.7 |
| nível + a favor da VWAP | 796 | -5.7 | -4.3 | +3.0 | 47% | -1.3 |
| manhã | 707 | -17.0 | -23.2 | -3.5 | 47% | -2.6 |
| tarde | 2.000 | -2.4 | -4.9 | -8.1 | 46% | -3.0 |
| primeiro do dia | 577 | -3.3 | -8.4 | -1.3 | 49% | -0.7 |
| candle verde (compra) | 1.343 | -1.7 | -5.8 | -19.4 | 46% | -2.4 |
| candle vermelho (venda) | 1.364 | -10.6 | -13.4 | +5.5 | 47% | -5.8 |

Auditoria: 704 dias usados de 716 (2 incompletos, 8 com gap grande, rolagens por calendário: 17). Candles verdes: 50%. Tocaram nível: 40%. A favor da VWAP: 71%.

## WDO · 2023-05-08 → 2026-02-04 (646 dias) · custo 1.24 pts

Candles de volume anormal: **9.0 por dia**.

| Grupo | n | 15 min | 30 min | 60 min | acerto 30 min | t (dias) 30 min |
|---|---|---|---|---|---|---|
| todos os candles de volume anormal | 5.794 | -0.2 | -0.0 | +0.2 | 47% | -2.6 |
| candles normais (comparação) | 53.021 | -0.0 | -0.0 | +0.0 | 47% | +0.1 |
| intensidade 2-3x | 4.131 | -0.1 | +0.0 | +0.2 | 46% | -1.3 |
| intensidade 3-5x | 1.348 | -0.4 | -0.2 | -0.2 | 49% | -2.2 |
| intensidade 5x ou mais | 315 | +0.2 | +0.5 | +2.5 | 44% | -1.4 |
| a favor da VWAP | 3.785 | -0.1 | +0.2 | +0.6 | 46% | -2.8 |
| contra a VWAP | 2.009 | -0.3 | -0.4 | -0.4 | 47% | -0.8 |
| tocou máxima/mínima dos dias anteriores | 1.811 | -0.3 | -0.1 | +0.3 | 45% | +0.6 |
| longe dos níveis | 3.983 | -0.1 | +0.1 | +0.2 | 47% | -1.0 |
| nível + a favor da VWAP | 1.272 | -0.4 | -0.2 | +0.5 | 44% | -0.7 |
| manhã | 1.773 | -0.0 | +0.2 | +0.6 | 49% | -0.9 |
| tarde | 4.021 | -0.2 | -0.1 | +0.0 | 46% | -4.2 |
| primeiro do dia | 629 | -0.1 | +0.5 | +0.7 | 50% | +1.1 |
| candle verde (compra) | 2.835 | -0.2 | +0.0 | +0.3 | 48% | -4.4 |
| candle vermelho (venda) | 2.959 | -0.2 | -0.0 | +0.1 | 46% | -2.9 |

Auditoria: 697 dias usados de 709 (2 incompletos, 8 com gap grande, rolagens por calendário: 35). Candles verdes: 49%. Tocaram nível: 31%. A favor da VWAP: 65%.

## Limitações
- Série contínua sem lado do agressor: o volume não diz se foi compra ou venda, só a cor do candle.
- Candles de volume anormal vêm em rajadas; o t por dia já trata isso, mas eventos do mesmo dia não são independentes.
- Rolagem por calendário: o dia exato da troca de contrato é estimado pelo maior gap dentro da janela.
