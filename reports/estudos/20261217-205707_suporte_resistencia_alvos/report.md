# Setup S2: compra no reteste do fundo, venda na resistência (10 ações, 5 min)

Gerado em 2026-12-17T20:57:07. Holdout não usado. Regras fixadas antes de rodar (ver `level_study.py`).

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
| **compra · limitada · fundo marcado · alvo resistência** | 6.703 | 33% | -0.134% | R$ -44.760 | 0.57 | -13.2 | 28% |
| ↳ aleatório com o mesmo stop/alvo | 6.703 | 38% | -0.092% | R$ -30.901 | 0.68 | -10.7 | 28% |
| **venda · limitada · fundo marcado · alvo resistência** | 6.756 | 34% | -0.134% | R$ -45.427 | 0.57 | -11.8 | 28% |
| ↳ aleatório com o mesmo stop/alvo | 6.756 | 38% | -0.098% | R$ -32.963 | 0.66 | -11.7 | 27% |
| **compra · limitada · fundo marcado · alvo 1:1** | 7.360 | 45% | -0.111% | R$ -41.007 | 0.58 | -14.7 | 44% |
| ↳ aleatório com o mesmo stop/alvo | 7.360 | 48% | -0.075% | R$ -27.619 | 0.70 | -12.1 | 45% |
| **venda · limitada · fundo marcado · alvo 1:1** | 7.366 | 45% | -0.111% | R$ -40.982 | 0.58 | -14.1 | 44% |
| ↳ aleatório com o mesmo stop/alvo | 7.366 | 48% | -0.079% | R$ -29.144 | 0.68 | -12.5 | 45% |

## Primeira variante da tabela, por recorte

| Grupo | Operações | Acerto | Média por op. (líquida) | Total (R$ 5 mil/op.) | Fator de lucro | t (dias) | Saiu no alvo |
|---|---|---|---|---|---|---|---|
| manhã | 3.300 | 31% | -0.141% | R$ -23.295 | 0.58 | -9.0 | 29% |
| tarde | 3.403 | 35% | -0.126% | R$ -21.465 | 0.57 | -8.8 | 28% |
| 1º reteste do nível | 5.607 | 33% | -0.134% | R$ -37.678 | 0.57 | -12.0 | 28% |
| nível já testado antes | 1.096 | 35% | -0.129% | R$ -7.082 | 0.57 | -7.2 | 29% |
| ano 2022 | 2.050 | 30% | -0.155% | R$ -15.854 | 0.55 | -7.0 | 27% |
| ano 2023 | 1.942 | 33% | -0.144% | R$ -13.987 | 0.55 | -8.8 | 29% |
| ano 2024 | 1.227 | 35% | -0.114% | R$ -6.984 | 0.60 | -5.7 | 29% |
| ano 2025 | 1.440 | 36% | -0.106% | R$ -7.603 | 0.62 | -5.0 | 29% |
| ano 2026 | 44 | 32% | -0.151% | R$ -331 | 0.48 | -3.0 | 25% |
| BBAS3 | 564 | 36% | -0.098% | R$ -2.764 | 0.66 | -4.4 | 31% |
| PETR4 | 828 | 32% | -0.138% | R$ -5.709 | 0.57 | -5.6 | 27% |
| VALE3 | 555 | 31% | -0.113% | R$ -3.144 | 0.56 | -5.3 | 23% |
| ITUB4 | 565 | 38% | -0.083% | R$ -2.341 | 0.70 | -4.2 | 31% |
| BBDC4 | 605 | 34% | -0.167% | R$ -5.055 | 0.51 | -7.9 | 29% |
| B3SA3 | 1.081 | 32% | -0.184% | R$ -9.949 | 0.50 | -9.7 | 28% |
| ABEV3 | 506 | 37% | -0.130% | R$ -3.302 | 0.59 | -5.3 | 32% |
| ITSA4 | 261 | 38% | -0.218% | R$ -2.845 | 0.43 | -6.5 | 33% |
| WEGE3 | 863 | 30% | -0.106% | R$ -4.572 | 0.62 | -5.2 | 24% |
| PETR3 | 875 | 33% | -0.116% | R$ -5.079 | 0.61 | -5.4 | 27% |

Risco médio 0.39% · alvo médio 0.72% · PSR 0% · saídas: stop 62%, alvo 28%, fim do dia 10%, stop (abriu além) 0%, stop (alvo no mesmo candle) 0%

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
