# Setup S8: PPI V com range e com teste de pouco volume

Gerado em 2026-12-27T20:58:45. Holdout não usado. Regras e critério em `setup_s8.py`, fixados antes de rodar.

| Ativo, regra e alvo | Veredito |
|---|---|
| WIN · V + range · 1:1 | inconclusivo |
| WIN · V + range · 2:1 | reprovado |
| WIN · V + teste com pouco volume · 1:1 | reprovado |
| WIN · V + teste com pouco volume · 2:1 | reprovado |
| WDO · V + range · 1:1 | reprovado |
| WDO · V + range · 2:1 | reprovado |
| WDO · V + teste com pouco volume · 1:1 | inconclusivo |
| WDO · V + teste com pouco volume · 2:1 | inconclusivo |

## WIN M5 · 2023-03-28 → 2026-02-04 (704 dias)

Pouco volume no teste: até 0.95 do volume médio da queda que formou o V.

### Alvo 1:1

| Grupo | Operações | Acerto | Risco mediano | Bruto (pts) | Líquido (pts) | Líquido (R) | Fator de lucro | t (dias) | 30 min sem stop (t) |
|---|---|---|---|---|---|---|---|---|---|
| **V + range** | 381 | 51% | 425 | +12.7 | +10.2 | +0.04 | 1.05 | +0.9 | +1.9 (+0.4) |
| **V + teste com pouco volume** | 288 | 48% | 600 | -5.3 | -7.8 | -0.03 | 0.96 | -0.0 | +3.6 (+0.3) |
| controle: teste com muito volume | 295 | 48% | 725 | -41.2 | -43.7 | -0.05 | 0.85 | -1.0 | +10.2 (+0.5) |
| V + range, compra | 190 | 54% | 405 | +27.4 | +24.9 | +0.08 | 1.15 | +0.9 | -2.3 (-0.1) |
| V + range, venda | 191 | 49% | 425 | -2.0 | -4.5 | -0.01 | 0.98 | -0.1 | +6.1 (+0.4) |
| V + range, rompe com volumão | 58 | 62% | 600 | +154.1 | +151.6 | +0.24 | 1.82 | +2.2 | +59.7 (+1.4) |
| V + range, rompe sem volumão | 323 | 49% | 390 | -12.7 | -15.2 | +0.00 | 0.92 | -0.6 | -8.5 (-0.6) |
| V + range, ano 2023 | 109 | 54% | 425 | +38.3 | +35.8 | +0.10 | 1.19 | +1.0 | +2.9 (+0.0) |
| V + range, ano 2024 | 142 | 51% | 352 | +2.1 | -0.4 | +0.01 | 1.00 | +0.2 | -8.1 (-0.1) |
| V + range, ano 2025 | 121 | 49% | 490 | +1.7 | -0.8 | +0.02 | 1.00 | +0.4 | +0.0 (+0.2) |
| V + range, ano 2026 | 9 | 44% | 575 | +15.6 | +13.1 | -0.05 | 1.04 | +0.0 | +172.2 (+1.0) |
| V + teste com pouco volume, compra | 140 | 49% | 635 | -2.9 | -5.4 | -0.03 | 0.97 | +0.1 | +3.3 (+0.3) |
| V + teste com pouco volume, venda | 148 | 47% | 570 | -7.7 | -10.2 | -0.04 | 0.95 | -0.2 | +3.9 (+0.2) |
| V + teste com pouco volume, ano 2023 | 71 | 49% | 590 | -5.2 | -7.7 | -0.04 | 0.97 | -0.1 | -5.5 (-0.3) |
| V + teste com pouco volume, ano 2024 | 105 | 47% | 525 | -26.5 | -29.0 | -0.06 | 0.85 | -0.7 | -3.4 (-0.3) |
| V + teste com pouco volume, ano 2025 | 106 | 49% | 700 | +14.3 | +11.8 | -0.01 | 1.06 | +0.6 | +15.9 (+0.7) |
| V + teste com pouco volume, ano 2026 | 6 | 50% | 585 | +15.8 | +13.3 | +0.08 | 1.06 | +0.1 | +16.7 (+0.2) |

- V + range: Sharpe 0.27, t +0.5, total +3872.5 pts, sem os 5 melhores dias -1515.0. Saídas: alvo 42%, stop 36%, fim do dia 21%.
- V + teste com pouco volume: Sharpe -0.17, t -0.3, total -2260.0 pts, sem os 5 melhores dias -7717.5. Saídas: fim do dia 49%, stop 26%, alvo 26%.
- controle: teste com muito volume: Sharpe -0.71, t -1.2, total -12882.5 pts, sem os 5 melhores dias -19792.5. Saídas: fim do dia 39%, stop 33%, alvo 28%.

| Hora sorteada | Operações | Risco mediano | Acerto | Líquido (pts) | Líquido (R) | 30 min sem stop |
|---|---|---|---|---|---|---|
| V + range | 381 | 425 | 49% (45% a 53%); superado em 81% | -10.7 (-39.3 a +21.9); superado em 86% | -0.03 (-0.10 a +0.05); superado em 90% | -5.3 (-24.4 a +15.9); superado em 76% |
| V + teste com pouco volume | 288 | 600 | 49% (45% a 53%); superado em 33% | -13.1 (-61.0 a +28.3); superado em 48% | -0.02 (-0.09 a +0.05); superado em 42% | -4.8 (-31.0 a +16.7); superado em 70% |

### Alvo 2:1

| Grupo | Operações | Acerto | Risco mediano | Bruto (pts) | Líquido (pts) | Líquido (R) | Fator de lucro | t (dias) | 30 min sem stop (t) |
|---|---|---|---|---|---|---|---|---|---|
| **V + range** | 373 | 40% | 425 | -13.0 | -15.5 | -0.02 | 0.93 | -0.1 | +2.3 (+0.6) |
| **V + teste com pouco volume** | 284 | 44% | 600 | -27.3 | -29.8 | -0.08 | 0.86 | -0.8 | +4.9 (+0.4) |
| controle: teste com muito volume | 290 | 42% | 722 | -54.4 | -56.9 | -0.07 | 0.82 | -1.1 | +9.6 (+0.7) |
| V + range, compra | 186 | 44% | 405 | +13.8 | +11.3 | +0.07 | 1.06 | +0.4 | -5.1 (-0.2) |
| V + range, venda | 187 | 37% | 430 | -39.6 | -42.1 | -0.11 | 0.83 | -1.0 | +9.6 (+0.6) |
| V + range, rompe com volumão | 58 | 50% | 600 | +87.8 | +85.3 | +0.12 | 1.38 | +1.1 | +59.7 (+1.4) |
| V + range, rompe sem volumão | 315 | 39% | 390 | -31.5 | -34.0 | -0.05 | 0.84 | -1.1 | -8.3 (-0.5) |
| V + range, ano 2023 | 106 | 41% | 428 | -10.6 | -13.1 | -0.01 | 0.95 | +0.0 | -0.5 (-0.0) |
| V + range, ano 2024 | 140 | 44% | 352 | +13.9 | +11.4 | +0.03 | 1.06 | +0.5 | -8.9 (-0.0) |
| V + range, ano 2025 | 118 | 38% | 498 | -36.9 | -39.4 | -0.08 | 0.83 | -0.5 | +5.1 (+0.4) |
| V + range, ano 2026 | 9 | 22% | 575 | -144.4 | -146.9 | -0.35 | 0.70 | -0.4 | +172.2 (+1.0) |
| V + teste com pouco volume, compra | 139 | 44% | 635 | -34.0 | -36.5 | -0.08 | 0.84 | -0.7 | +5.0 (+0.4) |
| V + teste com pouco volume, venda | 145 | 44% | 585 | -20.8 | -23.3 | -0.07 | 0.89 | -0.5 | +4.9 (+0.3) |
| V + teste com pouco volume, ano 2023 | 70 | 44% | 595 | -21.3 | -23.8 | -0.07 | 0.90 | -0.4 | -5.2 (-0.2) |
| V + teste com pouco volume, ano 2024 | 103 | 44% | 525 | -24.4 | -26.9 | -0.07 | 0.86 | -0.6 | -0.6 (+0.0) |
| V + teste com pouco volume, ano 2025 | 105 | 44% | 700 | -34.0 | -36.5 | -0.09 | 0.84 | -0.3 | +16.4 (+0.7) |
| V + teste com pouco volume, ano 2026 | 6 | 50% | 585 | -28.3 | -30.8 | +0.01 | 0.85 | -0.2 | +16.7 (+0.2) |

- V + range: Sharpe -0.36, t -0.6, total -5767.5 pts, sem os 5 melhores dias -14115.0. Saídas: stop 44%, fim do dia 42%, alvo 15%.
- V + teste com pouco volume: Sharpe -0.60, t -1.0, total -8455.0 pts, sem os 5 melhores dias -15332.5. Saídas: fim do dia 68%, stop 28%, alvo 5%.
- controle: teste com muito volume: Sharpe -0.83, t -1.4, total -16510.0 pts, sem os 5 melhores dias -26007.5. Saídas: fim do dia 55%, stop 36%, alvo 10%.

| Hora sorteada | Operações | Risco mediano | Acerto | Líquido (pts) | Líquido (R) | 30 min sem stop |
|---|---|---|---|---|---|---|
| V + range | 373 | 425 | 41% (36% a 45%); superado em 42% | -14.7 (-62.2 a +26.4); superado em 47% | -0.04 (-0.14 a +0.05); superado em 54% | -7.4 (-28.1 a +13.6); superado em 77% |
| V + teste com pouco volume | 284 | 600 | 45% (41% a 50%); superado em 28% | -11.0 (-52.1 a +40.4); superado em 28% | -0.02 (-0.10 a +0.06); superado em 11% | -4.4 (-27.8 a +15.7); superado em 72% |

## WIN M1 · 2026-02-10 → 2026-09-03 (136 dias)

Pouco volume no teste: até 1.08 do volume médio da queda que formou o V.

### Alvo 1:1

| Grupo | Operações | Acerto | Risco mediano | Bruto (pts) | Líquido (pts) | Líquido (R) | Fator de lucro | t (dias) | 30 min sem stop (t) |
|---|---|---|---|---|---|---|---|---|---|
| **V + range** | 88 | 49% | 672 | -31.9 | -34.4 | -0.08 | 0.90 | +0.3 | -7.0 (+0.3) |
| **V + teste com pouco volume** | 80 | 45% | 898 | -42.4 | -44.9 | -0.07 | 0.88 | -0.6 | +36.3 (+0.7) |
| controle: teste com muito volume | 66 | 52% | 1235 | -11.1 | -13.6 | -0.02 | 0.97 | -0.1 | -0.2 (-0.0) |
| V + range, compra | 41 | 46% | 675 | -67.3 | -69.8 | -0.12 | 0.80 | -0.6 | -29.1 (-0.4) |
| V + range, venda | 47 | 51% | 670 | -1.1 | -3.6 | -0.04 | 0.99 | +0.0 | +12.2 (+0.5) |
| V + range, rompe com volumão | 17 | 53% | 670 | +125.0 | +122.5 | +0.06 | 1.49 | +0.7 | +21.8 (+0.2) |
| V + range, rompe sem volumão | 71 | 48% | 675 | -69.5 | -72.0 | -0.11 | 0.79 | -0.2 | -13.9 (+0.1) |
| V + teste com pouco volume, compra | 45 | 40% | 880 | -94.0 | -96.5 | -0.14 | 0.76 | -0.8 | +22.8 (+0.6) |
| V + teste com pouco volume, venda | 35 | 51% | 1030 | +24.0 | +21.5 | +0.02 | 1.07 | +0.2 | +53.7 (+0.8) |

- V + range: Sharpe -0.69, t -0.5, total -3030.0 pts, sem os 5 melhores dias -9012.5. Saídas: stop 48%, alvo 41%, fim do dia 11%.
- V + teste com pouco volume: Sharpe -0.78, t -0.6, total -3590.0 pts, sem os 5 melhores dias -10020.0. Saídas: fim do dia 39%, alvo 31%, stop 30%.
- controle: teste com muito volume: Sharpe -0.15, t -0.1, total -895.0 pts, sem os 5 melhores dias -9312.5. Saídas: fim do dia 35%, stop 33%, alvo 32%.

| Hora sorteada | Operações | Risco mediano | Acerto | Líquido (pts) | Líquido (R) | 30 min sem stop |
|---|---|---|---|---|---|---|
| V + range | 88 | 672 | 49% (41% a 57%); superado em 43% | -20.6 (-122.1 a +83.0); superado em 44% | -0.03 (-0.18 a +0.12); superado em 32% | -10.2 (-77.6 a +64.9); superado em 56% |
| V + teste com pouco volume | 80 | 898 | 50% (40% a 60%); superado em 25% | -8.4 (-164.8 a +171.4); superado em 38% | -0.02 (-0.18 a +0.17); superado em 35% | -1.0 (-72.1 a +82.0); superado em 81% |

### Alvo 2:1

| Grupo | Operações | Acerto | Risco mediano | Bruto (pts) | Líquido (pts) | Líquido (R) | Fator de lucro | t (dias) | 30 min sem stop (t) |
|---|---|---|---|---|---|---|---|---|---|
| **V + range** | 88 | 40% | 672 | +1.3 | -1.2 | -0.06 | 1.00 | +0.6 | -7.0 (+0.3) |
| **V + teste com pouco volume** | 75 | 44% | 895 | +78.8 | +76.3 | +0.07 | 1.21 | +0.6 | +36.9 (+1.0) |
| controle: teste com muito volume | 66 | 50% | 1235 | +80.2 | +77.7 | +0.10 | 1.17 | +0.5 | -0.2 (-0.0) |
| V + range, compra | 41 | 34% | 675 | -108.0 | -110.5 | -0.15 | 0.74 | -1.0 | -29.1 (-0.4) |
| V + range, venda | 47 | 45% | 670 | +96.7 | +94.2 | +0.02 | 1.29 | +0.7 | +12.2 (+0.5) |
| V + range, rompe com volumão | 17 | 41% | 670 | +175.3 | +172.8 | +0.03 | 1.52 | +0.6 | +21.8 (+0.2) |
| V + range, rompe sem volumão | 71 | 39% | 675 | -40.4 | -42.9 | -0.08 | 0.89 | +0.1 | -13.9 (+0.1) |
| V + teste com pouco volume, compra | 44 | 41% | 878 | +102.5 | +100.0 | +0.09 | 1.25 | +0.6 | +14.0 (+0.5) |
| V + teste com pouco volume, venda | 31 | 48% | 1090 | +45.2 | +42.7 | +0.04 | 1.13 | +0.4 | +69.4 (+0.9) |

- V + range: Sharpe -0.02, t -0.0, total -105.0 pts, sem os 5 melhores dias -10647.5. Saídas: stop 56%, fim do dia 25%, alvo 19%.
- V + teste com pouco volume: Sharpe 0.93, t +0.7, total +5722.5 pts, sem os 5 melhores dias -5452.5. Saídas: fim do dia 52%, stop 31%, alvo 17%.
- controle: teste com muito volume: Sharpe 0.74, t +0.5, total +5125.0 pts, sem os 5 melhores dias -5967.5. Saídas: fim do dia 53%, stop 33%, alvo 14%.

| Hora sorteada | Operações | Risco mediano | Acerto | Líquido (pts) | Líquido (R) | 30 min sem stop |
|---|---|---|---|---|---|---|
| V + range | 88 | 672 | 41% (33% a 49%); superado em 33% | -1.8 (-136.3 a +132.7); superado em 52% | +0.00 (-0.20 a +0.19); superado em 30% | -6.6 (-85.2 a +87.1); superado em 51% |
| V + teste com pouco volume | 75 | 895 | 43% (35% a 51%); superado em 55% | -24.0 (-166.2 a +112.1); superado em 82% | -0.02 (-0.19 a +0.15); superado em 77% | -13.4 (-111.3 a +78.1); superado em 86% |

## WDO M5 · 2023-04-10 → 2026-02-05 (697 dias)

Pouco volume no teste: até 0.88 do volume médio da queda que formou o V.

### Alvo 1:1

| Grupo | Operações | Acerto | Risco mediano | Bruto (pts) | Líquido (pts) | Líquido (R) | Fator de lucro | t (dias) | 30 min sem stop (t) |
|---|---|---|---|---|---|---|---|---|---|
| **V + range** | 361 | 52% | 14 | +0.1 | -0.1 | +0.00 | 0.98 | -0.1 | +0.8 (+1.5) |
| **V + teste com pouco volume** | 301 | 51% | 19 | +0.4 | +0.1 | +0.00 | 1.02 | +0.2 | +0.1 (-0.1) |
| controle: teste com muito volume | 278 | 46% | 24 | -2.5 | -2.8 | -0.08 | 0.72 | -2.2 | -1.4 (-2.5) |
| V + range, compra | 170 | 56% | 14 | +1.5 | +1.2 | +0.09 | 1.20 | +1.0 | +0.5 (+0.9) |
| V + range, venda | 191 | 48% | 14 | -1.0 | -1.3 | -0.07 | 0.81 | -1.2 | +1.1 (+1.3) |
| V + range, rompe com volumão | 58 | 55% | 18 | +1.4 | +1.2 | +0.09 | 1.15 | +0.5 | +1.0 (+0.8) |
| V + range, rompe sem volumão | 303 | 51% | 14 | -0.1 | -0.4 | -0.01 | 0.94 | -0.3 | +0.8 (+1.4) |
| V + range, ano 2023 | 93 | 55% | 14 | +0.5 | +0.3 | +0.04 | 1.05 | +0.1 | -0.1 (-0.5) |
| V + range, ano 2024 | 125 | 56% | 14 | +1.5 | +1.2 | +0.06 | 1.21 | +0.8 | +0.7 (+0.8) |
| V + range, ano 2025 | 130 | 48% | 14 | -1.1 | -1.3 | -0.04 | 0.82 | -0.8 | +1.8 (+1.9) |
| V + range, ano 2026 | 13 | 38% | 13 | -3.5 | -3.7 | -0.29 | 0.50 | -1.0 | -1.2 (-1.3) |
| V + teste com pouco volume, compra | 140 | 51% | 18 | -0.1 | -0.3 | +0.00 | 0.96 | -0.1 | -0.1 (+0.1) |
| V + teste com pouco volume, venda | 161 | 52% | 19 | +0.7 | +0.5 | -0.00 | 1.08 | +0.8 | +0.2 (+0.2) |
| V + teste com pouco volume, ano 2023 | 68 | 46% | 19 | -0.7 | -1.0 | -0.04 | 0.86 | -0.6 | +0.4 (+0.3) |
| V + teste com pouco volume, ano 2024 | 104 | 54% | 19 | +1.4 | +1.2 | +0.03 | 1.19 | +1.0 | +1.0 (+0.8) |
| V + teste com pouco volume, ano 2025 | 117 | 53% | 20 | +0.5 | +0.2 | -0.00 | 1.04 | +0.1 | -1.0 (-1.0) |
| V + teste com pouco volume, ano 2026 | 12 | 42% | 17 | -3.9 | -4.1 | -0.02 | 0.50 | -0.9 | +0.2 (-0.2) |

- V + range: Sharpe -0.08, t -0.1, total -38.6 pts, sem os 5 melhores dias -223.2. Saídas: alvo 42%, stop 37%, fim do dia 21%.
- V + teste com pouco volume: Sharpe 0.08, t +0.1, total +35.8 pts, sem os 5 melhores dias -102.5. Saídas: fim do dia 47%, alvo 28%, stop 25%.
- controle: teste com muito volume: Sharpe -1.38, t -2.3, total -772.7 pts, sem os 5 melhores dias -1034.0. Saídas: fim do dia 46%, stop 29%, alvo 25%.

| Hora sorteada | Operações | Risco mediano | Acerto | Líquido (pts) | Líquido (R) | 30 min sem stop |
|---|---|---|---|---|---|---|
| V + range | 361 | 14 | 46% (42% a 50%); superado em 100% | -1.2 (-2.3 a -0.4); superado em 95% | -0.09 (-0.16 a -0.02); superado em 100% | -0.6 (-1.4 a +0.1); superado em 100% |
| V + teste com pouco volume | 301 | 19 | 47% (43% a 51%); superado em 97% | -1.1 (-2.4 a +0.0); superado em 96% | -0.06 (-0.12 a +0.00); superado em 93% | -0.4 (-1.1 a +0.4); superado em 86% |

### Alvo 2:1

| Grupo | Operações | Acerto | Risco mediano | Bruto (pts) | Líquido (pts) | Líquido (R) | Fator de lucro | t (dias) | 30 min sem stop (t) |
|---|---|---|---|---|---|---|---|---|---|
| **V + range** | 357 | 43% | 14 | -0.2 | -0.4 | -0.03 | 0.94 | -0.2 | +0.8 (+1.6) |
| **V + teste com pouco volume** | 291 | 46% | 19 | +0.7 | +0.5 | +0.02 | 1.07 | +0.7 | +0.2 (+0.2) |
| controle: teste com muito volume | 276 | 42% | 24 | -1.9 | -2.2 | -0.06 | 0.79 | -1.4 | -1.4 (-2.4) |
| V + range, compra | 169 | 47% | 14 | +0.6 | +0.4 | +0.05 | 1.06 | +0.3 | +0.6 (+0.9) |
| V + range, venda | 188 | 39% | 14 | -0.9 | -1.2 | -0.10 | 0.84 | -0.9 | +1.1 (+1.3) |
| V + range, rompe com volumão | 58 | 48% | 18 | +2.1 | +1.8 | +0.11 | 1.20 | +0.6 | +1.0 (+0.8) |
| V + range, rompe sem volumão | 299 | 42% | 14 | -0.6 | -0.9 | -0.05 | 0.88 | -0.7 | +0.8 (+1.6) |
| V + range, ano 2023 | 91 | 48% | 14 | +0.9 | +0.7 | +0.07 | 1.11 | +0.4 | +0.0 (-0.3) |
| V + range, ano 2024 | 124 | 47% | 14 | +1.3 | +1.1 | +0.02 | 1.16 | +0.7 | +0.7 (+0.8) |
| V + range, ano 2025 | 130 | 37% | 14 | -1.7 | -1.9 | -0.08 | 0.77 | -0.9 | +1.8 (+1.9) |
| V + range, ano 2026 | 12 | 25% | 13 | -8.0 | -8.3 | -0.65 | 0.17 | -3.4 | -1.0 (-0.9) |
| V + teste com pouco volume, compra | 136 | 43% | 19 | +0.2 | -0.1 | +0.01 | 0.99 | -0.0 | -0.1 (+0.1) |
| V + teste com pouco volume, venda | 155 | 48% | 20 | +1.2 | +0.9 | +0.03 | 1.15 | +1.1 | +0.4 (+0.5) |
| V + teste com pouco volume, ano 2023 | 68 | 44% | 19 | +1.2 | +1.0 | +0.10 | 1.14 | +0.5 | +0.4 (+0.3) |
| V + teste com pouco volume, ano 2024 | 101 | 49% | 19 | +1.7 | +1.4 | +0.06 | 1.21 | +1.0 | +1.0 (+1.0) |
| V + teste com pouco volume, ano 2025 | 111 | 46% | 20 | +0.3 | +0.0 | -0.04 | 1.00 | +0.1 | -0.7 (-0.7) |
| V + teste com pouco volume, ano 2026 | 11 | 27% | 18 | -6.7 | -6.9 | -0.17 | 0.23 | -1.3 | -0.3 (-0.4) |

- V + range: Sharpe -0.29, t -0.5, total -153.7 pts, sem os 5 melhores dias -423.5. Saídas: fim do dia 43%, stop 42%, alvo 15%.
- V + teste com pouco volume: Sharpe 0.27, t +0.4, total +136.7 pts, sem os 5 melhores dias -109.4. Saídas: fim do dia 62%, stop 26%, alvo 11%.
- controle: teste com muito volume: Sharpe -0.94, t -1.6, total -603.7 pts, sem os 5 melhores dias -992.0. Saídas: fim do dia 60%, stop 30%, alvo 9%.

| Hora sorteada | Operações | Risco mediano | Acerto | Líquido (pts) | Líquido (R) | 30 min sem stop |
|---|---|---|---|---|---|---|
| V + range | 357 | 14 | 39% (35% a 43%); superado em 92% | -1.3 (-2.4 a +0.2); superado em 85% | -0.10 (-0.19 a -0.00); superado em 89% | -0.5 (-1.0 a +0.1); superado em 100% |
| V + teste com pouco volume | 291 | 19 | 42% (38% a 46%); superado em 90% | -1.2 (-2.7 a +0.4); superado em 96% | -0.07 (-0.15 a +0.01); superado em 97% | -0.4 (-1.3 a +0.4); superado em 86% |

## WDO M1 · 2026-02-13 → 2026-09-04 (121 dias)

Pouco volume no teste: até 0.83 do volume médio da queda que formou o V.

### Alvo 1:1

| Grupo | Operações | Acerto | Risco mediano | Bruto (pts) | Líquido (pts) | Líquido (R) | Fator de lucro | t (dias) | 30 min sem stop (t) |
|---|---|---|---|---|---|---|---|---|---|
| **V + range** | 53 | 45% | 12 | -0.6 | -0.8 | -0.11 | 0.87 | -0.2 | -0.6 (-0.4) |
| **V + teste com pouco volume** | 63 | 44% | 16 | -0.7 | -0.9 | -0.12 | 0.86 | -0.8 | -0.9 (-1.2) |
| controle: teste com muito volume | 52 | 48% | 18 | +0.4 | +0.1 | -0.01 | 1.02 | +0.2 | -0.9 (-0.7) |
| V + range, compra | 26 | 27% | 12 | -5.6 | -5.9 | -0.41 | 0.35 | -2.2 | -3.2 (-2.7) |
| V + range, venda | 27 | 63% | 10 | +4.2 | +4.0 | +0.17 | 1.99 | +1.9 | +1.8 (+1.7) |
| V + range, rompe com volumão | 21 | 43% | 12 | -0.9 | -1.1 | -0.13 | 0.81 | -0.5 | -1.5 (-0.7) |
| V + range, rompe sem volumão | 32 | 47% | 12 | -0.4 | -0.7 | -0.10 | 0.90 | -0.3 | +0.0 (+0.0) |
| V + teste com pouco volume, compra | 33 | 42% | 16 | -1.5 | -1.7 | -0.18 | 0.75 | -0.6 | -2.1 (-1.4) |
| V + teste com pouco volume, venda | 30 | 47% | 16 | +0.3 | +0.0 | -0.05 | 1.00 | +0.1 | +0.5 (+0.5) |

- V + range: Sharpe -0.67, t -0.5, total -44.7 pts, sem os 5 melhores dias -161.5. Saídas: stop 42%, alvo 40%, fim do dia 19%.
- V + teste com pouco volume: Sharpe -0.72, t -0.5, total -57.1 pts, sem os 5 melhores dias -207.7. Saídas: fim do dia 36%, stop 35%, alvo 29%.
- controle: teste com muito volume: Sharpe 0.07, t +0.1, total +6.5 pts, sem os 5 melhores dias -144.3. Saídas: alvo 36%, stop 33%, fim do dia 31%.

| Hora sorteada | Operações | Risco mediano | Acerto | Líquido (pts) | Líquido (R) | 30 min sem stop |
|---|---|---|---|---|---|---|
| V + range | 53 | 12 | 47% (36% a 58%); superado em 31% | -0.8 (-3.8 a +1.9); superado em 51% | -0.08 (-0.29 a +0.13); superado em 43% | -0.4 (-1.8 a +1.3); superado em 44% |
| V + teste com pouco volume | 63 | 16 | 46% (38% a 56%); superado em 30% | -1.2 (-3.2 a +0.9); superado em 58% | -0.08 (-0.22 a +0.05); superado em 33% | -0.5 (-1.9 a +0.8); superado em 32% |

### Alvo 2:1

| Grupo | Operações | Acerto | Risco mediano | Bruto (pts) | Líquido (pts) | Líquido (R) | Fator de lucro | t (dias) | 30 min sem stop (t) |
|---|---|---|---|---|---|---|---|---|---|
| **V + range** | 52 | 38% | 12 | -0.5 | -0.7 | -0.06 | 0.89 | -0.1 | -0.6 (-0.4) |
| **V + teste com pouco volume** | 59 | 36% | 16 | -2.6 | -2.9 | -0.26 | 0.63 | -1.1 | -1.1 (-1.1) |
| controle: teste com muito volume | 52 | 48% | 18 | +2.4 | +2.2 | +0.11 | 1.29 | +0.9 | -0.9 (-0.7) |
| V + range, compra | 25 | 24% | 12 | -4.3 | -4.5 | -0.26 | 0.50 | -1.4 | -3.2 (-2.6) |
| V + range, venda | 27 | 52% | 10 | +3.0 | +2.8 | +0.12 | 1.56 | +1.2 | +1.8 (+1.7) |
| V + range, rompe com volumão | 21 | 29% | 12 | -2.0 | -2.3 | -0.17 | 0.65 | -0.6 | -1.5 (-0.7) |
| V + range, rompe sem volumão | 31 | 45% | 12 | +0.5 | +0.3 | +0.01 | 1.04 | +0.2 | +0.0 (+0.1) |
| V + teste com pouco volume, compra | 31 | 35% | 16 | -3.5 | -3.8 | -0.32 | 0.51 | -1.3 | -2.7 (-1.8) |
| V + teste com pouco volume, venda | 28 | 36% | 16 | -1.6 | -1.8 | -0.20 | 0.76 | -0.3 | +0.7 (+0.6) |

- V + range: Sharpe -0.50, t -0.3, total -39.0 pts, sem os 5 melhores dias -202.0. Saídas: stop 44%, fim do dia 38%, alvo 17%.
- V + teste com pouco volume: Sharpe -2.04, t -1.4, total -168.2 pts, sem os 5 melhores dias -327.0. Saídas: fim do dia 51%, stop 42%, alvo 7%.
- controle: teste com muito volume: Sharpe 1.06, t +0.7, total +114.5 pts, sem os 5 melhores dias -116.8. Saídas: fim do dia 50%, stop 33%, alvo 17%.

| Hora sorteada | Operações | Risco mediano | Acerto | Líquido (pts) | Líquido (R) | 30 min sem stop |
|---|---|---|---|---|---|---|
| V + range | 52 | 12 | 40% (31% a 50%); superado em 37% | -1.1 (-3.5 a +1.5); superado em 60% | -0.10 (-0.31 a +0.11); superado em 63% | -0.4 (-1.9 a +0.9); superado em 43% |
| V + teste com pouco volume | 59 | 16 | 40% (31% a 51%); superado em 21% | -1.7 (-4.7 a +1.1); superado em 26% | -0.12 (-0.32 a +0.09); superado em 13% | -0.7 (-2.3 a +0.4); superado em 28% |
