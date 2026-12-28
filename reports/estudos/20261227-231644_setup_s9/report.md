# Setup S9: PPI V com a regra do curso (mola / armadilha)

Gerado em 2026-12-27T23:16:45. Holdout não usado. Regras, fontes e critério em `setup_s9.py`, fixados antes de rodar.

| Ativo, entrada e alvo | Veredito |
|---|---|
| WIN · armadilha · aula | reprovado |
| WIN · armadilha · 1:1 | reprovado |
| WIN · armadilha · 2:1 | inconclusivo |
| WIN · teste de oferta · 1:1 | inconclusivo |
| WIN · teste de oferta · 2:1 | inconclusivo |
| WDO · armadilha · aula | reprovado |
| WDO · armadilha · 1:1 | reprovado |
| WDO · armadilha · 2:1 | reprovado |
| WDO · teste de oferta · 1:1 | reprovado |
| WDO · teste de oferta · 2:1 | inconclusivo |

## WIN M1 · 2026-02-10 → 2026-09-03 (136 dias)

| Grupo | Operações | Acerto | Risco mediano | Bruto (pts) | Líquido (pts) | Líquido (R) | Fator de lucro | t (dias) | 30 min sem stop (t) |
|---|---|---|---|---|---|---|---|---|---|
| **armadilha · aula** | 481 | 26% | 105 | -18.2 | -20.7 | -0.26 | 0.79 | -1.7 | +25.7 (+1.9) |
| **armadilha · 1:1** | 595 | 49% | 110 | -8.3 | -10.8 | -0.13 | 0.87 | -0.4 | +24.9 (+2.2) |
| **armadilha · 2:1** | 581 | 34% | 110 | +3.8 | +1.3 | -0.12 | 1.01 | +1.0 | +25.7 (+2.3) |
| **teste de oferta · 1:1** | 91 | 58% | 525 | +72.5 | +70.0 | +0.15 | 1.28 | +0.8 | +65.1 (+1.5) |
| **teste de oferta · 2:1** | 88 | 43% | 545 | +62.0 | +59.5 | +0.09 | 1.19 | +0.6 | +64.0 (+1.6) |
| **controle: rompe com volume · aula** | 335 | 33% | 100 | -9.3 | -11.8 | -0.11 | 0.87 | -0.7 | -8.1 (-1.5) |
| **controle: rompe com volume · 1:1** | 538 | 49% | 145 | -7.1 | -9.6 | -0.12 | 0.91 | -0.5 | +12.4 (+0.4) |
| **controle: rompe com volume · 2:1** | 476 | 33% | 150 | -23.2 | -25.7 | -0.11 | 0.83 | -0.8 | +4.6 (+0.7) |
| armadilha · aula, compra | 235 | 24% | 100 | -16.0 | -18.5 | -0.24 | 0.81 | -0.9 | +9.1 (+1.9) |
| armadilha · aula, venda | 246 | 28% | 105 | -20.2 | -22.7 | -0.27 | 0.77 | +0.2 | +41.5 (+2.3) |
| armadilha · 1:1, compra | 301 | 48% | 110 | -13.8 | -16.3 | -0.14 | 0.80 | +0.0 | +7.7 (+2.7) |
| armadilha · 1:1, venda | 294 | 50% | 110 | -2.6 | -5.1 | -0.12 | 0.93 | +1.1 | +42.5 (+3.1) |
| armadilha · 2:1, compra | 291 | 34% | 110 | +3.8 | +1.3 | -0.08 | 1.01 | +1.8 | +8.8 (+2.7) |
| armadilha · 2:1, venda | 290 | 33% | 110 | +3.8 | +1.3 | -0.16 | 1.01 | +1.3 | +42.6 (+3.1) |
| teste de oferta · 1:1, compra | 48 | 58% | 572 | +82.1 | +79.6 | +0.17 | 1.31 | +0.8 | +85.7 (+2.1) |
| teste de oferta · 1:1, venda | 43 | 58% | 470 | +61.7 | +59.2 | +0.12 | 1.24 | +0.7 | +42.1 (+0.7) |
| teste de oferta · 2:1, compra | 47 | 45% | 580 | +49.1 | +46.6 | +0.08 | 1.15 | +0.5 | +94.8 (+2.2) |
| teste de oferta · 2:1, venda | 41 | 41% | 470 | +76.8 | +74.3 | +0.10 | 1.23 | +0.6 | +28.8 (+0.5) |

- armadilha · aula: Sharpe -2.49, t -1.8, total -9947.5 pts, sem os 5 melhores dias -15480.0, alvo mediano 2.7x o risco. Saídas: stop 74%, alvo 26%, fim do dia 1%.
- armadilha · 1:1: Sharpe -2.08, t -1.5, total -6402.5 pts, sem os 5 melhores dias -10297.5, alvo mediano 1.0x o risco. Saídas: stop 51%, alvo 48%, fim do dia 0%.
- armadilha · 2:1: Sharpe 0.16, t +0.1, total +757.5 pts, sem os 5 melhores dias -6305.0, alvo mediano 2.0x o risco. Saídas: stop 66%, alvo 33%, fim do dia 0%.
- teste de oferta · 1:1: Sharpe 1.39, t +1.0, total +6367.5 pts, sem os 5 melhores dias -490.0, alvo mediano 1.0x o risco. Saídas: alvo 52%, stop 37%, fim do dia 11%.
- teste de oferta · 2:1: Sharpe 0.88, t +0.6, total +5240.0 pts, sem os 5 melhores dias -7332.5, alvo mediano 2.0x o risco. Saídas: stop 49%, fim do dia 26%, alvo 25%.
- controle: rompe com volume · aula: Sharpe -1.45, t -1.1, total -3952.5 pts, sem os 5 melhores dias -7707.5, alvo mediano 2.0x o risco. Saídas: stop 66%, alvo 32%, fim do dia 2%.
- controle: rompe com volume · 1:1: Sharpe -1.20, t -0.9, total -5180.0 pts, sem os 5 melhores dias -10112.5, alvo mediano 1.0x o risco. Saídas: stop 51%, alvo 48%, fim do dia 1%.
- controle: rompe com volume · 2:1: Sharpe -1.94, t -1.4, total -12235.0 pts, sem os 5 melhores dias -20605.0, alvo mediano 2.0x o risco. Saídas: stop 66%, alvo 32%, fim do dia 2%.

| Hora sorteada | Operações | Risco mediano | Acerto | Líquido (pts) | Líquido (R) | 30 min sem stop |
|---|---|---|---|---|---|---|
| armadilha · aula | 481 | 105 | 26% (23% a 30%); superado em 40% | -12.6 (-30.7 a +6.7); superado em 26% | -0.16 (-0.32 a +0.01); superado em 20% | -5.6 (-46.6 a +34.2); superado em 89% |
| armadilha · 1:1 | 595 | 110 | 47% (44% a 50%); superado em 73% | -13.5 (-24.1 a -1.9); superado em 60% | -0.14 (-0.21 a -0.08); superado em 63% | -10.0 (-45.3 a +25.0); superado em 95% |
| armadilha · 2:1 | 581 | 110 | 32% (29% a 36%); superado em 76% | -12.4 (-28.1 a +8.7); superado em 89% | -0.14 (-0.24 a -0.05); superado em 67% | -4.5 (-34.8 a +27.4); superado em 94% |
| teste de oferta · 1:1 | 91 | 525 | 49% (40% a 55%); superado em 98% | -20.8 (-147.8 a +66.2); superado em 95% | -0.03 (-0.21 a +0.08); superado em 98% | -12.6 (-108.8 a +70.7); superado em 94% |
| teste de oferta · 2:1 | 88 | 545 | 39% (32% a 47%); superado em 80% | +0.7 (-119.8 a +122.3); superado em 78% | +0.00 (-0.21 a +0.23); superado em 77% | +1.6 (-109.7 a +111.5); superado em 87% |

## WDO M1 · 2026-02-13 → 2026-09-04 (121 dias)

| Grupo | Operações | Acerto | Risco mediano | Bruto (pts) | Líquido (pts) | Líquido (R) | Fator de lucro | t (dias) | 30 min sem stop (t) |
|---|---|---|---|---|---|---|---|---|---|
| **armadilha · aula** | 258 | 28% | 3 | -0.9 | -1.1 | -0.36 | 0.64 | -2.7 | +0.9 (+2.0) |
| **armadilha · 1:1** | 432 | 42% | 3 | -0.9 | -1.2 | -0.34 | 0.56 | -4.6 | +0.1 (+1.0) |
| **armadilha · 2:1** | 405 | 30% | 3 | -0.8 | -1.1 | -0.31 | 0.66 | -2.0 | +0.3 (+1.5) |
| **teste de oferta · 1:1** | 77 | 53% | 9 | +0.2 | -0.0 | +0.02 | 1.00 | +0.2 | +0.7 (+1.2) |
| **teste de oferta · 2:1** | 74 | 41% | 9 | +0.4 | +0.1 | -0.00 | 1.02 | +0.2 | +0.7 (+1.2) |
| **controle: rompe com volume · aula** | 196 | 33% | 3 | -0.9 | -1.2 | -0.38 | 0.61 | -3.2 | +0.4 (+0.3) |
| **controle: rompe com volume · 1:1** | 493 | 43% | 4 | -0.9 | -1.2 | -0.30 | 0.62 | -4.1 | -0.1 (-0.6) |
| **controle: rompe com volume · 2:1** | 431 | 29% | 4 | -1.2 | -1.5 | -0.33 | 0.63 | -3.4 | -0.1 (-0.4) |
| armadilha · aula, compra | 140 | 27% | 3 | -1.0 | -1.3 | -0.39 | 0.58 | -1.9 | -0.0 (+1.2) |
| armadilha · aula, venda | 118 | 29% | 3 | -0.6 | -0.9 | -0.33 | 0.70 | -1.2 | +2.0 (+3.1) |
| armadilha · 1:1, compra | 220 | 44% | 3 | -0.7 | -1.0 | -0.29 | 0.62 | -2.2 | -0.5 (+0.4) |
| armadilha · 1:1, venda | 212 | 40% | 3 | -1.1 | -1.3 | -0.39 | 0.50 | -3.0 | +0.8 (+2.3) |
| armadilha · 2:1, compra | 209 | 31% | 3 | -0.7 | -0.9 | -0.26 | 0.70 | -1.1 | -0.4 (+0.6) |
| armadilha · 2:1, venda | 196 | 28% | 3 | -1.0 | -1.2 | -0.36 | 0.62 | -1.0 | +1.0 (+2.6) |
| teste de oferta · 1:1, compra | 40 | 55% | 8 | -0.3 | -0.6 | +0.05 | 0.89 | -0.1 | +1.7 (+1.8) |
| teste de oferta · 1:1, venda | 37 | 51% | 9 | +0.8 | +0.6 | -0.00 | 1.15 | +0.6 | -0.5 (-0.4) |
| teste de oferta · 2:1, compra | 39 | 33% | 8 | -1.8 | -2.1 | -0.14 | 0.71 | -0.7 | +1.8 (+1.9) |
| teste de oferta · 2:1, venda | 35 | 49% | 10 | +2.8 | +2.5 | +0.15 | 1.65 | +1.4 | -0.6 (-0.5) |

- armadilha · aula: Sharpe -4.53, t -3.1, total -282.4 pts, sem os 5 melhores dias -365.8, alvo mediano 1.9x o risco. Saídas: stop 72%, alvo 28%.
- armadilha · 1:1: Sharpe -8.50, t -5.9, total -498.2 pts, sem os 5 melhores dias -543.8, alvo mediano 1.0x o risco. Saídas: stop 58%, alvo 41%, fim do dia 0%.
- armadilha · 2:1: Sharpe -5.43, t -3.8, total -441.2 pts, sem os 5 melhores dias -535.6, alvo mediano 2.0x o risco. Saídas: stop 70%, alvo 29%, fim do dia 1%.
- teste de oferta · 1:1: Sharpe -0.02, t -0.0, total -1.5 pts, sem os 5 melhores dias -88.3, alvo mediano 1.0x o risco. Saídas: alvo 51%, stop 43%, fim do dia 6%.
- teste de oferta · 2:1: Sharpe 0.11, t +0.1, total +8.7 pts, sem os 5 melhores dias -135.8, alvo mediano 2.0x o risco. Saídas: stop 53%, alvo 26%, fim do dia 22%.
- controle: rompe com volume · aula: Sharpe -4.54, t -3.1, total -232.0 pts, sem os 5 melhores dias -300.7, alvo mediano 1.4x o risco. Saídas: stop 67%, alvo 33%.
- controle: rompe com volume · 1:1: Sharpe -7.23, t -5.0, total -585.8 pts, sem os 5 melhores dias -670.5, alvo mediano 1.0x o risco. Saídas: stop 57%, alvo 43%, fim do dia 1%.
- controle: rompe com volume · 2:1: Sharpe -6.07, t -4.2, total -635.9 pts, sem os 5 melhores dias -787.4, alvo mediano 2.0x o risco. Saídas: stop 70%, alvo 27%, fim do dia 3%.

| Hora sorteada | Operações | Risco mediano | Acerto | Líquido (pts) | Líquido (R) | 30 min sem stop |
|---|---|---|---|---|---|---|
| armadilha · aula | 258 | 3 | 27% (24% a 32%); superado em 56% | -1.2 (-1.7 a -0.6); superado em 71% | -0.44 (-0.57 a -0.24); superado em 84% | -0.4 (-1.2 a +0.5); superado em 99% |
| armadilha · 1:1 | 432 | 3 | 41% (37% a 45%); superado em 66% | -1.1 (-1.4 a -0.8); superado em 37% | -0.36 (-0.45 a -0.27); superado em 67% | -0.5 (-0.9 a +0.1); superado em 95% |
| armadilha · 2:1 | 405 | 3 | 27% (23% a 31%); superado em 78% | -1.2 (-1.7 a -0.8); superado em 62% | -0.39 (-0.52 a -0.29); superado em 86% | -0.4 (-1.0 a +0.1); superado em 99% |
| teste de oferta · 1:1 | 77 | 9 | 45% (36% a 53%); superado em 94% | -1.3 (-2.8 a +0.4); superado em 90% | -0.15 (-0.31 a +0.02); superado em 96% | -0.4 (-1.9 a +0.9); superado em 88% |
| teste de oferta · 2:1 | 74 | 9 | 36% (28% a 45%); superado em 79% | -1.4 (-3.6 a +0.9); superado em 85% | -0.16 (-0.39 a +0.06); superado em 83% | -0.4 (-1.9 a +1.1); superado em 87% |

## WIN M5 · 2023-03-28 → 2026-02-04 (704 dias)

| Grupo | Operações | Acerto | Risco mediano | Bruto (pts) | Líquido (pts) | Líquido (R) | Fator de lucro | t (dias) | 30 min sem stop (t) |
|---|---|---|---|---|---|---|---|---|---|
| **armadilha · aula** | 461 | 23% | 125 | -27.8 | -30.3 | -0.14 | 0.74 | -1.3 | -27.1 (-1.3) |
| **armadilha · 1:1** | 582 | 39% | 145 | -20.7 | -23.2 | -0.14 | 0.78 | -1.5 | -20.1 (-1.0) |
| **armadilha · 2:1** | 576 | 27% | 145 | -37.1 | -39.6 | -0.21 | 0.69 | -2.6 | -20.4 (-1.0) |
| **teste de oferta · 1:1** | 76 | 46% | 642 | -47.2 | -49.7 | -0.11 | 0.80 | -0.9 | -61.3 (-1.9) |
| **teste de oferta · 2:1** | 76 | 43% | 642 | -23.9 | -26.4 | -0.09 | 0.90 | -0.5 | -61.3 (-1.9) |
| **controle: rompe com volume · aula** | 370 | 28% | 125 | -15.0 | -17.5 | -0.16 | 0.85 | -1.1 | +12.2 (+0.3) |
| **controle: rompe com volume · 1:1** | 603 | 43% | 190 | -0.3 | -2.8 | -0.10 | 0.98 | -0.1 | +1.5 (-1.0) |
| **controle: rompe com volume · 2:1** | 581 | 34% | 190 | +4.4 | +1.9 | -0.11 | 1.01 | +0.6 | +0.7 (-0.7) |
| armadilha · aula, compra | 220 | 25% | 120 | -22.6 | -25.1 | -0.11 | 0.78 | -0.6 | -4.5 (-0.1) |
| armadilha · aula, venda | 241 | 22% | 130 | -32.6 | -35.1 | -0.16 | 0.72 | -0.9 | -47.7 (-1.0) |
| armadilha · aula, ano 2023 | 112 | 29% | 155 | +2.1 | -0.4 | +0.40 | 1.00 | +0.2 | +4.6 (+0.1) |
| armadilha · aula, ano 2024 | 177 | 23% | 120 | -17.9 | -20.4 | -0.20 | 0.81 | -0.4 | +12.1 (+1.1) |
| armadilha · aula, ano 2025 | 156 | 21% | 118 | -45.8 | -48.3 | -0.36 | 0.59 | -1.4 | -69.4 (-1.6) |
| armadilha · aula, ano 2026 | 16 | 0% | 130 | -171.2 | -173.8 | -1.07 | 0.00 | -7.2 | -270.0 (-2.3) |
| armadilha · 1:1, compra | 276 | 41% | 140 | -17.8 | -20.3 | -0.10 | 0.80 | -0.6 | -2.6 (+0.2) |
| armadilha · 1:1, venda | 306 | 38% | 145 | -23.3 | -25.8 | -0.18 | 0.76 | -1.1 | -35.9 (-0.7) |
| armadilha · 1:1, ano 2023 | 146 | 43% | 160 | -5.1 | -7.6 | +0.03 | 0.93 | -0.3 | +24.0 (+0.7) |
| armadilha · 1:1, ano 2024 | 222 | 42% | 130 | -5.2 | -7.7 | -0.12 | 0.91 | +0.0 | +7.4 (+0.8) |
| armadilha · 1:1, ano 2025 | 195 | 37% | 145 | -33.9 | -36.4 | -0.22 | 0.68 | -1.3 | -65.1 (-1.7) |
| armadilha · 1:1, ano 2026 | 19 | 5% | 140 | -186.1 | -188.6 | -0.95 | 0.02 | -5.2 | -218.7 (-1.7) |
| armadilha · 2:1, compra | 274 | 29% | 140 | -25.9 | -28.4 | -0.15 | 0.77 | -0.8 | -1.1 (+0.3) |
| armadilha · 2:1, venda | 302 | 25% | 145 | -47.2 | -49.7 | -0.28 | 0.63 | -2.1 | -37.8 (-0.8) |
| armadilha · 2:1, ano 2023 | 145 | 32% | 160 | -17.0 | -19.5 | +0.02 | 0.86 | -0.4 | +24.7 (+0.8) |
| armadilha · 2:1, ano 2024 | 217 | 27% | 130 | -20.3 | -22.8 | -0.21 | 0.79 | -1.0 | +7.1 (+0.8) |
| armadilha · 2:1, ano 2025 | 195 | 25% | 145 | -56.5 | -59.0 | -0.32 | 0.57 | -2.2 | -65.1 (-1.7) |
| armadilha · 2:1, ano 2026 | 19 | 5% | 140 | -182.4 | -184.9 | -0.90 | 0.04 | -5.0 | -218.7 (-1.7) |
| teste de oferta · 1:1, compra | 38 | 47% | 690 | -6.3 | -8.8 | -0.06 | 0.96 | -0.1 | -28.0 (-0.6) |
| teste de oferta · 1:1, venda | 38 | 45% | 618 | -88.0 | -90.5 | -0.16 | 0.65 | -1.1 | -94.6 (-1.9) |
| teste de oferta · 1:1, ano 2023 | 23 | 35% | 585 | -144.3 | -146.8 | -0.25 | 0.55 | -1.3 | -71.1 (-1.5) |
| teste de oferta · 1:1, ano 2024 | 24 | 42% | 602 | -91.5 | -94.0 | -0.14 | 0.65 | -0.8 | -83.5 (-1.7) |
| teste de oferta · 1:1, ano 2025 | 26 | 54% | 678 | +36.5 | +34.0 | -0.02 | 1.17 | +0.2 | -53.8 (-0.8) |
| teste de oferta · 1:1, ano 2026 | 3 | 100% | 900 | +326.7 | +324.2 | +0.30 | inf | +2.4 | +126.7 (+0.6) |
| teste de oferta · 2:1, compra | 38 | 42% | 690 | +6.1 | +3.6 | -0.07 | 1.01 | +0.1 | -28.0 (-0.6) |
| teste de oferta · 2:1, venda | 38 | 45% | 618 | -53.8 | -56.3 | -0.11 | 0.78 | -0.6 | -94.6 (-1.9) |
| teste de oferta · 2:1, ano 2023 | 23 | 30% | 585 | -135.9 | -138.4 | -0.24 | 0.59 | -1.0 | -71.1 (-1.5) |
| teste de oferta · 2:1, ano 2024 | 24 | 38% | 602 | -76.9 | -79.4 | -0.14 | 0.72 | -0.6 | -83.5 (-1.7) |
| teste de oferta · 2:1, ano 2025 | 26 | 54% | 678 | +83.7 | +81.2 | +0.05 | 1.41 | +0.5 | -53.8 (-0.8) |
| teste de oferta · 2:1, ano 2026 | 3 | 100% | 900 | +326.7 | +324.2 | +0.30 | inf | +2.4 | +126.7 (+0.6) |

- armadilha · aula: Sharpe -1.40, t -2.3, total -13977.5 pts, sem os 5 melhores dias -19535.0, alvo mediano 3.0x o risco. Saídas: stop 76%, alvo 19%, fim do dia 5%.
- armadilha · 1:1: Sharpe -1.47, t -2.5, total -13505.0 pts, sem os 5 melhores dias -17427.5, alvo mediano 1.0x o risco. Saídas: stop 60%, alvo 38%, fim do dia 2%.
- armadilha · 2:1: Sharpe -2.12, t -3.5, total -22785.0 pts, sem os 5 melhores dias -28047.5, alvo mediano 2.0x o risco. Saídas: stop 72%, alvo 24%, fim do dia 4%.
- teste de oferta · 1:1: Sharpe -0.49, t -0.8, total -3775.0 pts, sem os 5 melhores dias -8492.5, alvo mediano 1.0x o risco. Saídas: fim do dia 42%, stop 36%, alvo 22%.
- teste de oferta · 2:1: Sharpe -0.23, t -0.4, total -2005.0 pts, sem os 5 melhores dias -9020.0, alvo mediano 2.0x o risco. Saídas: fim do dia 57%, stop 37%, alvo 7%.
- controle: rompe com volume · aula: Sharpe -0.71, t -1.2, total -6460.0 pts, sem os 5 melhores dias -12882.5, alvo mediano 2.2x o risco. Saídas: stop 71%, alvo 22%, fim do dia 7%.
- controle: rompe com volume · 1:1: Sharpe -0.13, t -0.2, total -1697.5 pts, sem os 5 melhores dias -7650.0, alvo mediano 1.0x o risco. Saídas: stop 54%, alvo 40%, fim do dia 6%.
- controle: rompe com volume · 2:1: Sharpe 0.07, t +0.1, total +1107.5 pts, sem os 5 melhores dias -9560.0, alvo mediano 2.0x o risco. Saídas: stop 62%, alvo 23%, fim do dia 15%.

| Hora sorteada | Operações | Risco mediano | Acerto | Líquido (pts) | Líquido (R) | 30 min sem stop |
|---|---|---|---|---|---|---|
| armadilha · aula | 461 | 125 | 26% (23% a 29%); superado em 11% | -13.1 (-30.7 a +9.2); superado em 6% | -0.14 (-0.29 a +0.03); superado em 56% | -3.5 (-24.9 a +19.5); superado em 3% |
| armadilha · 1:1 | 582 | 145 | 41% (37% a 44%); superado em 19% | -13.1 (-29.6 a +2.4); superado em 16% | -0.15 (-0.24 a -0.05); superado em 47% | -6.3 (-29.3 a +12.2); superado em 11% |
| armadilha · 2:1 | 576 | 145 | 31% (28% a 34%); superado em 1% | -13.3 (-31.6 a +5.6); superado em 3% | -0.14 (-0.23 a -0.04); superado em 11% | -5.2 (-27.4 a +16.5); superado em 14% |
| teste de oferta · 1:1 | 76 | 642 | 49% (38% a 58%); superado em 29% | -20.9 (-135.8 a +85.6); superado em 32% | -0.03 (-0.23 a +0.13); superado em 21% | -3.6 (-55.4 a +53.3); superado em 3% |
| teste de oferta · 2:1 | 76 | 642 | 45% (35% a 54%); superado em 30% | -3.1 (-118.9 a +126.3); superado em 33% | -0.01 (-0.20 a +0.18); superado em 24% | -9.2 (-84.4 a +55.2); superado em 9% |

## WDO M5 · 2023-04-10 → 2026-02-05 (697 dias)

| Grupo | Operações | Acerto | Risco mediano | Bruto (pts) | Líquido (pts) | Líquido (R) | Fator de lucro | t (dias) | 30 min sem stop (t) |
|---|---|---|---|---|---|---|---|---|---|
| **armadilha · aula** | 435 | 26% | 6 | -1.1 | -1.3 | -0.29 | 0.72 | -1.7 | -0.4 (-0.1) |
| **armadilha · 1:1** | 549 | 42% | 6 | -0.8 | -1.0 | -0.23 | 0.75 | -1.8 | -0.6 (-0.6) |
| **armadilha · 2:1** | 540 | 29% | 6 | -1.2 | -1.4 | -0.27 | 0.71 | -2.4 | -0.5 (-0.4) |
| **teste de oferta · 1:1** | 77 | 38% | 22 | -3.1 | -3.3 | -0.14 | 0.61 | -1.8 | -0.6 (-0.6) |
| **teste de oferta · 2:1** | 77 | 36% | 22 | -2.2 | -2.5 | -0.11 | 0.71 | -1.2 | -0.6 (-0.6) |
| **controle: rompe com volume · aula** | 324 | 31% | 6 | -0.4 | -0.6 | -0.22 | 0.87 | -0.9 | -0.2 (-0.9) |
| **controle: rompe com volume · 1:1** | 539 | 45% | 8 | -0.3 | -0.5 | -0.16 | 0.88 | -1.0 | -0.4 (-1.9) |
| **controle: rompe com volume · 2:1** | 522 | 37% | 8 | -0.0 | -0.3 | -0.12 | 0.95 | +0.1 | -0.5 (-1.7) |
| armadilha · aula, compra | 231 | 29% | 6 | -0.5 | -0.8 | -0.16 | 0.83 | -0.0 | -0.2 (+0.4) |
| armadilha · aula, venda | 204 | 23% | 6 | -1.8 | -2.0 | -0.43 | 0.60 | -1.6 | -0.6 (+0.0) |
| armadilha · aula, ano 2023 | 105 | 30% | 6 | -0.2 | -0.5 | -0.19 | 0.89 | -0.6 | +0.1 (-0.1) |
| armadilha · aula, ano 2024 | 157 | 24% | 5 | -1.3 | -1.6 | -0.33 | 0.68 | -0.7 | -0.3 (+0.8) |
| armadilha · aula, ano 2025 | 151 | 25% | 6 | -1.4 | -1.6 | -0.33 | 0.68 | -1.4 | -1.1 (-1.0) |
| armadilha · aula, ano 2026 | 22 | 27% | 6 | -2.0 | -2.3 | -0.25 | 0.52 | -0.8 | +1.8 (+1.4) |
| armadilha · 1:1, compra | 290 | 45% | 6 | -0.5 | -0.7 | -0.18 | 0.81 | -0.6 | -0.3 (-0.0) |
| armadilha · 1:1, venda | 259 | 39% | 6 | -1.1 | -1.3 | -0.29 | 0.68 | -1.5 | -1.0 (-0.6) |
| armadilha · 1:1, ano 2023 | 133 | 50% | 6 | +0.5 | +0.2 | -0.09 | 1.07 | +0.7 | -0.5 (-0.5) |
| armadilha · 1:1, ano 2024 | 193 | 38% | 6 | -1.0 | -1.2 | -0.29 | 0.71 | -1.1 | -0.3 (+0.7) |
| armadilha · 1:1, ano 2025 | 196 | 40% | 6 | -1.3 | -1.5 | -0.27 | 0.65 | -2.1 | -1.2 (-1.5) |
| armadilha · 1:1, ano 2026 | 27 | 41% | 6 | -2.0 | -2.3 | -0.22 | 0.48 | -1.1 | +1.2 (+1.2) |
| armadilha · 2:1, compra | 284 | 32% | 6 | -0.8 | -1.0 | -0.20 | 0.79 | -0.7 | -0.3 (+0.1) |
| armadilha · 2:1, venda | 256 | 25% | 6 | -1.6 | -1.9 | -0.35 | 0.64 | -1.9 | -0.8 (-0.3) |
| armadilha · 2:1, ano 2023 | 130 | 34% | 6 | -0.5 | -0.7 | -0.20 | 0.83 | -1.0 | -0.1 (-0.2) |
| armadilha · 2:1, ano 2024 | 190 | 27% | 6 | -1.0 | -1.3 | -0.31 | 0.74 | -0.7 | -0.3 (+0.7) |
| armadilha · 2:1, ano 2025 | 193 | 28% | 6 | -1.7 | -1.9 | -0.29 | 0.64 | -2.4 | -1.2 (-1.4) |
| armadilha · 2:1, ano 2026 | 27 | 30% | 6 | -2.1 | -2.3 | -0.21 | 0.52 | -0.7 | +1.2 (+1.2) |
| teste de oferta · 1:1, compra | 43 | 42% | 22 | -0.3 | -0.5 | -0.01 | 0.92 | -0.2 | +0.6 (+0.5) |
| teste de oferta · 1:1, venda | 34 | 32% | 20 | -6.6 | -6.8 | -0.31 | 0.36 | -2.5 | -2.1 (-1.5) |
| teste de oferta · 1:1, ano 2023 | 23 | 43% | 22 | -3.0 | -3.3 | -0.08 | 0.61 | -1.0 | -1.8 (-1.3) |
| teste de oferta · 1:1, ano 2024 | 26 | 38% | 22 | -0.6 | -0.9 | -0.01 | 0.88 | -0.3 | +3.1 (+1.9) |
| teste de oferta · 1:1, ano 2025 | 27 | 30% | 22 | -5.9 | -6.1 | -0.34 | 0.41 | -1.9 | -3.1 (-1.9) |
| teste de oferta · 2:1, compra | 43 | 42% | 22 | +1.2 | +0.9 | +0.05 | 1.14 | +0.3 | +0.6 (+0.5) |
| teste de oferta · 2:1, venda | 34 | 29% | 20 | -6.5 | -6.8 | -0.31 | 0.38 | -2.3 | -2.1 (-1.5) |
| teste de oferta · 2:1, ano 2023 | 23 | 43% | 22 | -3.3 | -3.5 | -0.09 | 0.58 | -1.1 | -1.8 (-1.3) |
| teste de oferta · 2:1, ano 2024 | 26 | 35% | 22 | +2.2 | +1.9 | +0.10 | 1.26 | +0.4 | +3.1 (+1.9) |
| teste de oferta · 2:1, ano 2025 | 27 | 30% | 22 | -5.9 | -6.2 | -0.35 | 0.40 | -1.9 | -3.1 (-1.9) |

- armadilha · aula: Sharpe -1.56, t -2.6, total -586.4 pts, sem os 5 melhores dias -810.5, alvo mediano 2.4x o risco. Saídas: stop 70%, alvo 19%, fim do dia 10%.
- armadilha · 1:1: Sharpe -1.71, t -2.8, total -558.8 pts, sem os 5 melhores dias -707.8, alvo mediano 1.0x o risco. Saídas: stop 56%, alvo 40%, fim do dia 4%.
- armadilha · 2:1: Sharpe -1.90, t -3.2, total -767.1 pts, sem os 5 melhores dias -973.7, alvo mediano 2.0x o risco. Saídas: stop 66%, alvo 24%, fim do dia 10%.
- teste de oferta · 1:1: Sharpe -1.06, t -1.8, total -255.0 pts, sem os 5 melhores dias -381.8, alvo mediano 1.0x o risco. Saídas: fim do dia 51%, stop 29%, alvo 21%.
- teste de oferta · 2:1: Sharpe -0.70, t -1.2, total -190.5 pts, sem os 5 melhores dias -391.3, alvo mediano 2.0x o risco. Saídas: fim do dia 66%, stop 29%, alvo 5%.
- controle: rompe com volume · aula: Sharpe -0.62, t -1.0, total -197.3 pts, sem os 5 melhores dias -362.3, alvo mediano 2.0x o risco. Saídas: stop 67%, alvo 27%, fim do dia 6%.
- controle: rompe com volume · 1:1: Sharpe -0.69, t -1.2, total -288.9 pts, sem os 5 melhores dias -453.4, alvo mediano 1.0x o risco. Saídas: stop 50%, alvo 40%, fim do dia 9%.
- controle: rompe com volume · 2:1: Sharpe -0.29, t -0.5, total -145.8 pts, sem os 5 melhores dias -360.1, alvo mediano 2.0x o risco. Saídas: stop 57%, alvo 25%, fim do dia 18%.

| Hora sorteada | Operações | Risco mediano | Acerto | Líquido (pts) | Líquido (R) | 30 min sem stop |
|---|---|---|---|---|---|---|
| armadilha · aula | 435 | 6 | 28% (25% a 30%); superado em 14% | -1.3 (-1.9 a -0.7); superado em 47% | -0.27 (-0.38 a -0.16); superado em 42% | -0.6 (-1.3 a +0.1); superado em 68% |
| armadilha · 1:1 | 549 | 6 | 42% (39% a 45%); superado em 52% | -1.1 (-1.7 a -0.5); superado em 64% | -0.23 (-0.30 a -0.16); superado em 56% | -0.5 (-1.1 a +0.1); superado em 41% |
| armadilha · 2:1 | 540 | 6 | 31% (28% a 34%); superado em 13% | -1.2 (-1.9 a -0.6); superado em 29% | -0.24 (-0.33 a -0.16); superado em 26% | -0.5 (-1.0 a +0.2); superado em 45% |
| teste de oferta · 1:1 | 77 | 22 | 46% (39% a 56%); superado em 4% | -1.3 (-4.0 a +1.3); superado em 9% | -0.07 (-0.20 a +0.07); superado em 17% | -0.5 (-2.0 a +1.0); superado em 46% |
| teste de oferta · 2:1 | 77 | 22 | 43% (34% a 51%); superado em 11% | -1.2 (-4.4 a +1.8); superado em 28% | -0.06 (-0.22 a +0.09); superado em 32% | -0.5 (-2.0 a +1.1); superado em 46% |
