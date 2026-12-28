# Setup S6: reteste da faixa dos primeiros 15 minutos

Gerado em 2026-12-27T19:56:17. Holdout não usado. Regras e critério em `setup_s6.py`, fixados antes de rodar.

**Veredito:** WIN inconclusivo, WDO reprovado.

- **Hora sorteada:** mesmo minuto, lado e stop em um dia sorteado, 100 vezes: média (faixa de 90%).

## WIN M5 · 2023-03-28 → 2026-02-04 (704 dias)

Dias: operou 647, rompeu e não voltou 54, abertura fora das 09:00 3.

| Grupo | Operações | Acerto | Risco mediano | Bruto (pts) | Líquido (pts) | Líquido (R) | Fator de lucro | t (dias) | 30 min sem stop (t) |
|---|---|---|---|---|---|---|---|---|---|
| **S6** | 647 | 38% | 500 | +4.5 | +2.0 | -0.02 | 1.01 | +0.1 | -37.5 (-2.7) |
| compra | 338 | 38% | 482 | +7.1 | +4.6 | -0.02 | 1.02 | +0.1 | -45.6 (-2.4) |
| venda | 309 | 39% | 510 | +1.6 | -0.9 | -0.02 | 1.00 | -0.0 | -28.6 (-1.4) |
| faixa pequena (risco até 500) | 325 | 36% | 400 | +19.0 | +16.5 | +0.02 | 1.07 | +0.5 | -35.3 (-2.0) |
| faixa grande (acima de 500) | 322 | 41% | 650 | -10.1 | -12.6 | -0.06 | 0.96 | -0.3 | -39.7 (-1.9) |
| entrada até 10h | 369 | 40% | 495 | +38.8 | +36.3 | +0.05 | 1.12 | +0.9 | -30.0 (-1.7) |
| entrada depois das 10h | 278 | 36% | 508 | -41.1 | -43.6 | -0.11 | 0.85 | -1.1 | -47.4 (-2.2) |
| ano 2023 | 172 | 34% | 438 | -49.3 | -51.8 | -0.10 | 0.83 | -1.1 | -38.0 (-1.6) |
| ano 2024 | 232 | 40% | 475 | -2.4 | -4.9 | -0.02 | 0.98 | -0.1 | -73.6 (-3.2) |
| ano 2025 | 222 | 39% | 565 | -10.7 | -13.2 | -0.01 | 0.96 | -0.3 | -11.9 (-0.5) |
| ano 2026 | 21 | 57% | 945 | +682.1 | +679.6 | +0.50 | 3.00 | +2.1 | +94.8 (+1.1) |

Pelo total de cada dia: Sharpe 0.04, t +0.1. Total +1287.5 pts, sem os 5 melhores dias -13300.0. Saídas: stop 54%, fim do dia 24%, alvo 23%.

| Comparação | Operações | Risco mediano | Acerto | Líquido (pts) | Líquido (R) | 30 min sem stop |
|---|---|---|---|---|---|---|
| Hora sorteada | 647 | 500 | 39% (36% a 42%); superado em 31% | -1.8 (-41.7 a +55.6); superado em 57% | -0.01 (-0.08 a +0.08); superado em 45% | -4.3 (-25.6 a +16.7); superado em 0% |

## WIN M1 · 2026-02-10 → 2026-09-03 (136 dias)

Dias: operou 130, rompeu e não voltou 4, não rompeu 1, abertura fora das 09:00 1.

| Grupo | Operações | Acerto | Risco mediano | Bruto (pts) | Líquido (pts) | Líquido (R) | Fator de lucro | t (dias) | 30 min sem stop (t) |
|---|---|---|---|---|---|---|---|---|---|
| **S6** | 130 | 42% | 1195 | +21.2 | +18.7 | +0.01 | 1.03 | +0.2 | +14.7 (+0.3) |
| compra | 59 | 42% | 1140 | +129.3 | +126.8 | +0.08 | 1.25 | +0.7 | +49.3 (+0.7) |
| venda | 71 | 42% | 1215 | -68.6 | -71.1 | -0.05 | 0.88 | -0.5 | -14.0 (-0.2) |
| faixa pequena (risco até 1195) | 66 | 38% | 940 | -51.7 | -54.2 | -0.03 | 0.90 | -0.4 | -48.5 (-0.8) |
| faixa grande (acima de 1195) | 64 | 47% | 1470 | +96.5 | +94.0 | +0.04 | 1.15 | +0.5 | +79.9 (+1.1) |
| entrada até 10h | 94 | 40% | 1188 | +14.8 | +12.3 | +0.02 | 1.02 | +0.1 | +23.6 (+0.5) |
| entrada depois das 10h | 36 | 47% | 1200 | +37.9 | +35.4 | -0.03 | 1.07 | +0.2 | -8.5 (-0.1) |

Pelo total de cada dia: Sharpe 0.22, t +0.2. Total +2435.0 pts, sem os 5 melhores dias -11382.5. Saídas: stop 44%, fim do dia 43%, alvo 13%.

| Comparação | Operações | Risco mediano | Acerto | Líquido (pts) | Líquido (R) | 30 min sem stop |
|---|---|---|---|---|---|---|
| Hora sorteada | 130 | 1195 | 42% (35% a 48%); superado em 46% | -4.3 (-200.6 a +175.4); superado em 56% | -0.00 (-0.18 a +0.15); superado em 54% | -8.5 (-87.5 a +77.2); superado em 68% |

## WDO M5 · 2023-04-10 → 2026-02-05 (697 dias)

Dias: rompeu e não voltou 74, operou 619, abertura fora das 09:00 2, não rompeu 2.

| Grupo | Operações | Acerto | Risco mediano | Bruto (pts) | Líquido (pts) | Líquido (R) | Fator de lucro | t (dias) | 30 min sem stop (t) |
|---|---|---|---|---|---|---|---|---|---|
| **S6** | 619 | 40% | 17 | -0.5 | -0.8 | -0.04 | 0.92 | -0.9 | -0.4 (-0.9) |
| compra | 329 | 40% | 16 | -0.2 | -0.4 | -0.02 | 0.96 | -0.3 | -0.6 (-0.9) |
| venda | 290 | 40% | 18 | -1.0 | -1.2 | -0.07 | 0.88 | -0.9 | -0.2 (-0.3) |
| faixa pequena (risco até 17) | 318 | 39% | 13 | +0.0 | -0.2 | -0.03 | 0.98 | -0.2 | +0.1 (+0.2) |
| faixa grande (acima de 17) | 301 | 42% | 22 | -1.2 | -1.4 | -0.06 | 0.89 | -0.9 | -0.9 (-1.2) |
| entrada até 10h | 419 | 40% | 16 | -0.4 | -0.6 | -0.03 | 0.94 | -0.6 | -0.3 (-0.6) |
| entrada depois das 10h | 200 | 42% | 18 | -0.9 | -1.1 | -0.08 | 0.89 | -0.7 | -0.5 (-0.6) |
| ano 2023 | 159 | 38% | 16 | -1.1 | -1.4 | -0.11 | 0.86 | -0.8 | -0.1 (-0.1) |
| ano 2024 | 214 | 42% | 18 | +1.0 | +0.7 | +0.03 | 1.07 | +0.4 | -0.8 (-1.0) |
| ano 2025 | 221 | 40% | 18 | -1.7 | -1.9 | -0.07 | 0.82 | -1.3 | -0.4 (-0.6) |
| ano 2026 | 25 | 40% | 14 | +0.5 | +0.3 | +0.05 | 1.03 | +0.1 | +1.1 (+0.3) |

Pelo total de cada dia: Sharpe -0.52, t -0.9. Total -485.1 pts, sem os 5 melhores dias -812.4. Saídas: stop 53%, fim do dia 25%, alvo 22%.

| Comparação | Operações | Risco mediano | Acerto | Líquido (pts) | Líquido (R) | 30 min sem stop |
|---|---|---|---|---|---|---|
| Hora sorteada | 619 | 17 | 38% (35% a 41%); superado em 82% | -1.1 (-2.3 a +0.4); superado em 61% | -0.07 (-0.14 a +0.01); superado em 67% | -0.5 (-1.2 a +0.2); superado em 58% |

## WDO M1 · 2026-02-13 → 2026-09-04 (121 dias)

Dias: operou 111, rompeu e não voltou 9, abertura fora das 09:00 1.

| Grupo | Operações | Acerto | Risco mediano | Bruto (pts) | Líquido (pts) | Líquido (R) | Fator de lucro | t (dias) | 30 min sem stop (t) |
|---|---|---|---|---|---|---|---|---|---|
| **S6** | 111 | 32% | 14 | -2.2 | -2.5 | -0.25 | 0.73 | -1.4 | +0.7 (+0.9) |
| compra | 64 | 28% | 14 | -5.0 | -5.2 | -0.39 | 0.48 | -2.6 | -0.1 (-0.1) |
| venda | 47 | 38% | 14 | +1.5 | +1.2 | -0.06 | 1.14 | +0.4 | +1.9 (+1.5) |
| faixa pequena (risco até 14) | 56 | 20% | 11 | -5.9 | -6.1 | -0.56 | 0.34 | -3.9 | -0.5 (-0.4) |
| faixa grande (acima de 14) | 55 | 45% | 20 | +1.4 | +1.2 | +0.06 | 1.13 | +0.4 | +2.0 (+1.8) |
| entrada até 10h | 92 | 32% | 14 | -2.5 | -2.7 | -0.30 | 0.70 | -1.4 | +0.3 (+0.4) |
| entrada depois das 10h | 19 | 37% | 15 | -1.0 | -1.2 | -0.02 | 0.87 | -0.3 | +2.7 (+1.6) |

Pelo total de cada dia: Sharpe -1.99, t -1.4. Total -275.1 pts, sem os 5 melhores dias -517.9. Saídas: stop 60%, fim do dia 22%, alvo 18%.

| Comparação | Operações | Risco mediano | Acerto | Líquido (pts) | Líquido (R) | 30 min sem stop |
|---|---|---|---|---|---|---|
| Hora sorteada | 111 | 14 | 36% (31% a 43%); superado em 11% | -2.0 (-4.6 a +0.5); superado em 39% | -0.14 (-0.29 a +0.04); superado em 11% | -0.6 (-2.0 a +0.6); superado em 96% |
