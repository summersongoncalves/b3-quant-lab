# Setup S4: defesa na VWAP ancorada no volumão

Gerado em 2026-12-27T17:07:10. Holdout não usado. Regras em `setup_s4.py`. Entradas das 10:00 às 16:00. Só a favor da direção do dia.

- **R:** o risco, distância da entrada ao stop.
- **Candle comum:** mesma regra com a VWAP nascendo em candles de volume normal, nos mesmos horários.
- **Hora sorteada:** mesmo minuto do relógio, lado e stop, em um dia sorteado.
- Cada comparação foi sorteada 100 vezes: média (faixa de 90%) e em quantos sorteios o setup foi melhor. Só acima de ~95% chama atenção.
- **t (dias):** usa a média das operações de cada dia; acima de ~2 é difícil ser acaso.

## WIN M1 · 2026-02-10 → 2026-09-03 (136 dias)

2997 volumões → 594 com reteste válido → 302 seguraram (51%) → 143 operações (alvo 1:1).
Em candles comuns a VWAP segurou 55% (faixa 51% a 58%).

### Alvo 1:1

| Grupo | Operações | Acerto | Risco mediano | Bruto (pts) | Líquido (pts) | Líquido (R) | Fator de lucro | t (dias) | 30 min sem stop (t) |
|---|---|---|---|---|---|---|---|---|---|
| **S4** | 143 | 54% | 290 | +25.2 | +22.7 | +0.05 | 1.14 | +0.4 | -7.6 (-0.6) |
| compra | 64 | 55% | 315 | +44.8 | +42.3 | +0.07 | 1.25 | +0.4 | +1.1 (-0.7) |
| venda | 79 | 53% | 270 | +9.4 | +6.9 | +0.03 | 1.04 | -0.1 | -14.7 (-0.4) |
| volumão laranja | 123 | 54% | 305 | +27.4 | +24.9 | +0.04 | 1.15 | +0.4 | -7.1 (-0.7) |
| volumão vermelho | 20 | 55% | 252 | +12.0 | +9.5 | +0.07 | 1.06 | -0.1 | -10.8 (-0.2) |
| volumão antes das 10h | 28 | 43% | 398 | -66.8 | -69.3 | -0.24 | 0.71 | -0.7 | +4.3 (+0.0) |
| volumão 10h em diante | 115 | 57% | 275 | +47.6 | +45.1 | +0.12 | 1.30 | +0.8 | -10.5 (-0.7) |
| entrada 10h-12h59 | 73 | 48% | 465 | +17.7 | +15.2 | -0.07 | 1.07 | +0.5 | -54.8 (-0.9) |
| entrada 13h em diante | 70 | 60% | 220 | +33.0 | +30.5 | +0.17 | 1.28 | +0.6 | +41.6 (+1.2) |
| espera até 30 min | 124 | 56% | 268 | +47.5 | +45.0 | +0.09 | 1.31 | +0.8 | -25.5 (-1.0) |
| espera acima de 30 min | 19 | 42% | 595 | -120.0 | -122.5 | -0.21 | 0.61 | -0.9 | +109.2 (+1.1) |
| risco até 290 pts | 72 | 54% | 178 | +14.3 | +11.8 | +0.03 | 1.14 | +0.2 | +2.8 (-0.0) |
| risco acima de 290 pts | 71 | 54% | 510 | +36.3 | +33.8 | +0.07 | 1.14 | +0.6 | -18.2 (-0.6) |

Pelo total de cada dia: Sharpe 0.87, t +0.6 (é o t que vale para o bolso).

| Comparação | Operações | Risco mediano | Acerto | Líquido (pts) | Líquido (R) | 30 min sem stop |
|---|---|---|---|---|---|---|
| Candle comum | 126 | 212 | 47% (42% a 53%); superado em 96% | -24.9 (-64.4 a +19.3); superado em 96% | -0.12 (-0.23 a -0.00); superado em 99% | +22.8 (-32.4 a +94.1); superado em 25% |
| Hora sorteada | 143 | 290 | 49% (43% a 56%); superado em 83% | -14.0 (-69.7 a +44.7); superado em 84% | -0.06 (-0.18 a +0.09); superado em 88% | -3.7 (-77.0 a +66.3); superado em 48% |

### Alvo 2:1

| Grupo | Operações | Acerto | Risco mediano | Bruto (pts) | Líquido (pts) | Líquido (R) | Fator de lucro | t (dias) | 30 min sem stop (t) |
|---|---|---|---|---|---|---|---|---|---|
| **S4** | 132 | 42% | 312 | +79.2 | +76.7 | +0.23 | 1.37 | +1.3 | +5.1 (-0.3) |
| compra | 59 | 41% | 320 | +103.0 | +100.5 | +0.20 | 1.46 | +0.9 | +4.7 (-0.5) |
| venda | 73 | 44% | 275 | +60.0 | +57.5 | +0.25 | 1.29 | +0.8 | +5.3 (-0.1) |
| volumão laranja | 116 | 42% | 318 | +83.6 | +81.1 | +0.23 | 1.39 | +1.3 | +2.3 (-0.4) |
| volumão vermelho | 16 | 44% | 280 | +47.2 | +44.7 | +0.21 | 1.21 | +0.2 | +25.0 (+0.1) |
| volumão antes das 10h | 28 | 36% | 398 | +19.3 | +16.8 | -0.06 | 1.06 | +0.1 | +4.3 (+0.0) |
| volumão 10h em diante | 104 | 44% | 288 | +95.3 | +92.8 | +0.30 | 1.49 | +1.5 | +5.3 (-0.2) |
| entrada 10h-12h59 | 73 | 38% | 465 | +77.2 | +74.7 | +0.09 | 1.28 | +0.9 | -48.2 (-0.9) |
| entrada 13h em diante | 59 | 47% | 230 | +81.7 | +79.2 | +0.39 | 1.58 | +1.4 | +71.0 (+2.2) |
| espera até 30 min | 113 | 44% | 275 | +113.9 | +111.4 | +0.29 | 1.61 | +1.7 | -12.4 (-0.6) |
| espera acima de 30 min | 19 | 32% | 595 | -127.1 | -129.6 | -0.18 | 0.63 | -0.9 | +109.2 (+1.1) |
| risco até 312 pts | 66 | 44% | 190 | +62.5 | +60.0 | +0.26 | 1.54 | +1.0 | +25.7 (+0.3) |
| risco acima de 312 pts | 66 | 41% | 532 | +95.9 | +93.4 | +0.19 | 1.31 | +0.9 | -15.5 (-0.3) |

Pelo total de cada dia: Sharpe 2.02, t +1.5 (é o t que vale para o bolso).

| Comparação | Operações | Risco mediano | Acerto | Líquido (pts) | Líquido (R) | 30 min sem stop |
|---|---|---|---|---|---|---|
| Candle comum | 123 | 214 | 33% (27% a 39%); superado em 99% | -19.7 (-83.3 a +45.7); superado em 100% | -0.12 (-0.31 a +0.05); superado em 100% | +22.4 (-33.9 a +91.5); superado em 37% |
| Hora sorteada | 132 | 312 | 35% (28% a 41%); superado em 98% | -10.2 (-100.9 a +69.3); superado em 96% | -0.07 (-0.28 a +0.11); superado em 98% | -4.4 (-96.6 a +72.4); superado em 54% |

## WIN M5 · 2023-03-28 → 2026-02-04 (704 dias)

4440 volumões → 3205 com reteste válido → 1953 seguraram (61%) → 958 operações (alvo 1:1).
Em candles comuns a VWAP segurou 54% (faixa 51% a 56%).

### Alvo 1:1

| Grupo | Operações | Acerto | Risco mediano | Bruto (pts) | Líquido (pts) | Líquido (R) | Fator de lucro | t (dias) | 30 min sem stop (t) |
|---|---|---|---|---|---|---|---|---|---|
| **S4** | 958 | 51% | 375 | +1.9 | -0.6 | -0.00 | 1.00 | -0.4 | +3.6 (-0.4) |
| compra | 475 | 50% | 390 | +7.2 | +4.7 | -0.02 | 1.02 | -1.3 | +2.5 (-2.8) |
| venda | 483 | 51% | 365 | -3.3 | -5.8 | +0.01 | 0.97 | -1.6 | +4.6 (-1.8) |
| volumão laranja | 807 | 49% | 365 | -7.1 | -9.6 | -0.02 | 0.95 | -0.9 | -0.4 (-0.4) |
| volumão vermelho | 151 | 56% | 435 | +50.2 | +47.7 | +0.10 | 1.23 | +0.9 | +24.6 (+0.6) |
| volumão antes das 10h | 159 | 49% | 315 | +9.2 | +6.7 | -0.05 | 1.04 | +0.2 | +7.8 (+0.2) |
| volumão 10h em diante | 799 | 51% | 385 | +0.5 | -2.0 | +0.01 | 0.99 | -0.5 | +2.7 (-0.7) |
| entrada 10h-12h59 | 939 | 50% | 375 | -2.0 | -4.5 | -0.01 | 0.98 | -0.6 | +3.2 (-0.6) |
| entrada 13h em diante | 19 | 63% | 455 | +195.0 | +192.5 | +0.23 | 2.41 | +1.3 | +19.5 (+0.1) |
| espera até 30 min | 865 | 51% | 380 | +4.2 | +1.7 | +0.01 | 1.01 | -0.1 | +4.1 (-0.4) |
| espera acima de 30 min | 93 | 46% | 370 | -19.6 | -22.1 | -0.12 | 0.90 | -0.5 | -1.7 (-0.0) |
| risco até 375 pts | 480 | 50% | 275 | +1.0 | -1.5 | -0.01 | 0.99 | -0.6 | +10.6 (+0.2) |
| risco acima de 375 pts | 478 | 51% | 510 | +2.9 | +0.4 | +0.00 | 1.00 | -0.1 | -3.5 (-0.1) |
| ano 2023 | 226 | 42% | 418 | -58.5 | -61.0 | -0.17 | 0.74 | -1.9 | -31.0 (-1.1) |
| ano 2024 | 349 | 50% | 335 | -5.8 | -8.3 | -0.01 | 0.95 | -0.4 | -0.8 (-0.9) |
| ano 2025 | 356 | 56% | 388 | +49.3 | +46.8 | +0.11 | 1.25 | +1.3 | +27.4 (+0.6) |
| ano 2026 | 27 | 56% | 455 | -16.9 | -19.4 | +0.03 | 0.92 | +0.2 | +35.7 (+0.9) |

Pelo total de cada dia: Sharpe -0.02, t -0.0 (é o t que vale para o bolso).

| Comparação | Operações | Risco mediano | Acerto | Líquido (pts) | Líquido (R) | 30 min sem stop |
|---|---|---|---|---|---|---|
| Candle comum | 203 | 230 | 46% (41% a 51%); superado em 95% | -14.2 (-46.8 a +9.3); superado em 79% | -0.10 (-0.19 a -0.00); superado em 95% | +1.6 (-33.3 a +29.9); superado em 46% |
| Hora sorteada | 958 | 375 | 48% (45% a 51%); superado em 92% | -8.9 (-33.8 a +13.1); superado em 77% | -0.03 (-0.09 a +0.02); superado em 81% | -3.7 (-20.6 a +14.7); superado em 70% |

### Alvo 2:1

| Grupo | Operações | Acerto | Risco mediano | Bruto (pts) | Líquido (pts) | Líquido (R) | Fator de lucro | t (dias) | 30 min sem stop (t) |
|---|---|---|---|---|---|---|---|---|---|
| **S4** | 848 | 39% | 375 | +19.8 | +17.3 | +0.04 | 1.07 | +1.5 | +0.7 (+1.1) |
| compra | 423 | 41% | 385 | +37.1 | +34.6 | +0.06 | 1.15 | +0.5 | -0.1 (-1.5) |
| venda | 425 | 37% | 365 | +2.5 | +0.0 | +0.02 | 1.00 | -0.4 | +1.4 (-0.7) |
| volumão laranja | 721 | 38% | 365 | +8.6 | +6.1 | +0.03 | 1.03 | +0.8 | -1.8 (+0.9) |
| volumão vermelho | 127 | 46% | 435 | +83.5 | +81.0 | +0.12 | 1.33 | +1.3 | +14.7 (+0.5) |
| volumão antes das 10h | 159 | 36% | 315 | +1.3 | -1.2 | -0.04 | 0.99 | -0.0 | +7.8 (+0.2) |
| volumão 10h em diante | 689 | 40% | 390 | +24.1 | +21.6 | +0.06 | 1.09 | +1.5 | -1.0 (+0.6) |
| entrada 10h-12h59 | 831 | 39% | 375 | +13.2 | +10.7 | +0.04 | 1.04 | +1.1 | -0.1 (+1.0) |
| entrada 13h em diante | 17 | 53% | 455 | +343.5 | +341.0 | +0.26 | 3.16 | +1.2 | +37.6 (+0.3) |
| espera até 30 min | 755 | 40% | 375 | +25.1 | +22.6 | +0.06 | 1.10 | +1.8 | +0.9 (+1.1) |
| espera acima de 30 min | 93 | 34% | 370 | -23.3 | -25.8 | -0.11 | 0.90 | -0.4 | -1.7 (-0.0) |
| risco até 375 pts | 427 | 37% | 270 | +23.6 | +21.1 | +0.07 | 1.13 | +1.3 | +8.7 (+0.3) |
| risco acima de 375 pts | 421 | 41% | 515 | +15.9 | +13.4 | +0.01 | 1.04 | +0.9 | -7.5 (+0.8) |
| ano 2023 | 207 | 35% | 415 | -40.0 | -42.5 | -0.12 | 0.84 | -0.6 | -34.1 (-0.3) |
| ano 2024 | 308 | 37% | 335 | -10.4 | -12.9 | -0.02 | 0.94 | +0.4 | -18.8 (-0.2) |
| ano 2025 | 310 | 44% | 385 | +90.1 | +87.6 | +0.20 | 1.38 | +2.2 | +42.8 (+1.9) |
| ano 2026 | 23 | 43% | 470 | +13.9 | +11.4 | +0.06 | 1.04 | +0.3 | +7.0 (+0.8) |

Pelo total de cada dia: Sharpe 0.50, t +0.8 (é o t que vale para o bolso).

| Comparação | Operações | Risco mediano | Acerto | Líquido (pts) | Líquido (R) | 30 min sem stop |
|---|---|---|---|---|---|---|
| Candle comum | 199 | 229 | 34% (30% a 38%); superado em 98% | -1.4 (-34.8 a +35.0); superado em 79% | -0.04 (-0.16 a +0.08); superado em 91% | +0.2 (-35.5 a +27.2); superado em 46% |
| Hora sorteada | 848 | 375 | 37% (35% a 40%); superado em 92% | -4.1 (-29.1 a +22.5); superado em 89% | -0.02 (-0.08 a +0.05); superado em 94% | -5.8 (-26.3 a +22.0); superado em 63% |
