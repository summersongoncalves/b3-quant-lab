# Setup S2: compra no reteste do fundo, venda na resistência (10 ações, 5 min)

Gerado em 2026-12-17T18:32:14. Holdout não usado. Regras fixadas antes de rodar (ver `level_study.py`).

## Como ler
- Stop 0.3% abaixo do fundo; o fundo só vale depois de o preço subir 2× o stop. Alvo = topo entre o fundo e a volta.
- **Média por op.**: ganho líquido (taxas B3 + deslizamento no stop) em % do preço de entrada.
- **Total**: soma em R$ operando R$ 5 mil por vez (≈ 300 BBAS3).
- **Fator de lucro**: ganhos ÷ perdas; acima de 1 ganha.
- **t (dias)**: cada dia vale uma observação; acima de ~2 começa a ser difícil ser acaso.
- **Aleatório**: as mesmas operações (mesmo stop e alvo) em dia e hora sorteados. Se o nível importa, o real tem que ganhar do aleatório.

## Resultado

| Grupo | Operações | Acerto | Média por op. (líquida) | Total (R$ 5 mil/op.) | Fator de lucro | t (dias) | Saiu no alvo |
|---|---|---|---|---|---|---|---|
| **compra · limitada · fundo marcado** | 6.631 | 31% | -0.136% | R$ -44.938 | 0.58 | -12.7 | 24% |
| ↳ aleatório com o mesmo stop/alvo | 6.631 | 36% | -0.089% | R$ -29.386 | 0.70 | -9.9 | 24% |
| **venda · limitada · fundo marcado** | 6.651 | 32% | -0.140% | R$ -46.526 | 0.57 | -11.8 | 24% |
| ↳ aleatório com o mesmo stop/alvo | 6.651 | 37% | -0.098% | R$ -32.670 | 0.67 | -10.7 | 23% |
| **compra · confirmação · fundo marcado** | 372 | 40% | -0.120% | R$ -2.229 | 0.66 | -3.2 | 27% |
| ↳ aleatório com o mesmo stop/alvo | 372 | 40% | -0.094% | R$ -1.750 | 0.70 | -2.9 | 23% |
| **venda · confirmação · fundo marcado** | 347 | 33% | -0.212% | R$ -3.677 | 0.46 | -6.6 | 21% |
| ↳ aleatório com o mesmo stop/alvo | 347 | 44% | -0.062% | R$ -1.079 | 0.79 | -2.3 | 24% |
| **compra · limitada · dia anterior** | 1.974 | 28% | -0.150% | R$ -14.806 | 0.56 | -4.7 | 13% |
| ↳ aleatório com o mesmo stop/alvo | 1.974 | 34% | -0.105% | R$ -10.397 | 0.66 | -6.1 | 12% |
| **venda · limitada · dia anterior** | 2.034 | 28% | -0.139% | R$ -14.097 | 0.60 | -5.5 | 14% |
| ↳ aleatório com o mesmo stop/alvo | 2.034 | 34% | -0.124% | R$ -12.572 | 0.60 | -7.5 | 12% |

## Teste principal (compra · limitada · fundo marcado) por recorte

| Grupo | Operações | Acerto | Média por op. (líquida) | Total (R$ 5 mil/op.) | Fator de lucro | t (dias) | Saiu no alvo |
|---|---|---|---|---|---|---|---|
| manhã | 3.289 | 30% | -0.142% | R$ -23.355 | 0.58 | -9.0 | 27% |
| tarde | 3.342 | 33% | -0.129% | R$ -21.582 | 0.57 | -8.7 | 21% |
| 1º reteste do nível | 5.571 | 31% | -0.136% | R$ -37.859 | 0.58 | -11.4 | 24% |
| nível já testado antes | 1.060 | 32% | -0.134% | R$ -7.079 | 0.57 | -7.3 | 23% |
| ano 2022 | 2.027 | 29% | -0.154% | R$ -15.611 | 0.56 | -7.0 | 24% |
| ano 2023 | 1.915 | 31% | -0.143% | R$ -13.677 | 0.57 | -8.0 | 25% |
| ano 2024 | 1.218 | 33% | -0.119% | R$ -7.245 | 0.59 | -5.2 | 23% |
| ano 2025 | 1.428 | 34% | -0.112% | R$ -8.008 | 0.61 | -5.2 | 23% |
| ano 2026 | 43 | 28% | -0.185% | R$ -397 | 0.38 | -3.5 | 16% |
| BBAS3 | 564 | 35% | -0.088% | R$ -2.494 | 0.70 | -3.9 | 26% |
| PETR4 | 818 | 30% | -0.137% | R$ -5.605 | 0.58 | -5.1 | 22% |
| VALE3 | 548 | 28% | -0.122% | R$ -3.347 | 0.54 | -5.4 | 17% |
| ITUB4 | 559 | 35% | -0.090% | R$ -2.504 | 0.68 | -4.2 | 25% |
| BBDC4 | 605 | 33% | -0.166% | R$ -5.021 | 0.52 | -7.7 | 26% |
| B3SA3 | 1.072 | 31% | -0.190% | R$ -10.195 | 0.50 | -9.7 | 26% |
| ABEV3 | 506 | 36% | -0.129% | R$ -3.271 | 0.60 | -5.1 | 29% |
| ITSA4 | 235 | 32% | -0.248% | R$ -2.917 | 0.40 | -6.8 | 26% |
| WEGE3 | 856 | 28% | -0.106% | R$ -4.549 | 0.63 | -4.8 | 21% |
| PETR3 | 868 | 31% | -0.116% | R$ -5.036 | 0.62 | -5.2 | 24% |

Risco médio 0.39% · alvo médio 0.82% · PSR 0% · saídas: stop 63%, alvo 24%, fim do dia 13%, stop (abriu além) 0%, stop (alvo no mesmo candle) 0%

## Auditoria

| Ação | Período | Dias usados | Incompletos | Gap grande |
|---|---|---|---|---|
| BBAS3 | 2022-05-03 → 2026-01-19 | 917 de 929 | 1 | 10 |
| PETR4 | 2022-03-02 → 2025-11-17 | 919 de 931 | 1 | 10 |
| VALE3 | 2022-04-29 → 2026-01-13 | 915 de 927 | 1 | 10 |
| ITUB4 | 2022-04-29 → 2026-01-13 | 915 de 927 | 0 | 10 |
| BBDC4 | 2022-05-02 → 2026-01-13 | 914 de 926 | 0 | 10 |
| B3SA3 | 2022-04-27 → 2026-01-12 | 917 de 928 | 0 | 9 |
| ABEV3 | 2022-05-03 → 2026-01-13 | 913 de 925 | 0 | 10 |
| ITSA4 | 2022-05-03 → 2026-01-13 | 914 de 925 | 1 | 9 |
| WEGE3 | 2022-05-02 → 2026-01-13 | 914 de 926 | 1 | 10 |
| PETR3 | 2022-04-26 → 2026-01-12 | 917 de 929 | 1 | 10 |

## Limitações
- Candles de 5 min: dentro do candle não se sabe a ordem dos preços, por isso stop e alvo no mesmo candle contam como stop.
- Ordem limitada: assumimos execução quando o preço chega no nível (1 centavo além da ordem); na fila real algumas não executariam.
- Preços sem ajuste de proventos: só afeta o nível do dia anterior em dias ex-dividendo.
- Venda descoberta em day trade é permitida na B3, mas aluguel/limites da corretora não foram modelados.
