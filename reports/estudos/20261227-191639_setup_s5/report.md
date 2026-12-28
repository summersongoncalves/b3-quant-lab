# Setup S5: Padrão V com reteste de até 90%

Gerado em 2026-12-27T19:16:39. Holdout não usado. Regras e critério em `setup_s5.py`, fixados antes de rodar.

**Veredito:** alvo 1:1 reprovado, alvo 2:1 inconclusivo.

- **R:** o risco, distância da entrada ao stop (1 tick além da ponta do V).
- **Hora sorteada:** mesmo minuto, lado e stop em um dia sorteado, 100 vezes: média (faixa de 90%).
- O amigo ainda não tinha avaliado os desenhos: esta é a nossa definição de V.

## WIN M1 · 2026-02-10 → 2026-09-03 (136 dias)

### Alvo 1:1

| Grupo | Operações | Acerto | Risco mediano | Bruto (pts) | Líquido (pts) | Líquido (R) | Fator de lucro | t (dias) | 30 min sem stop (t) |
|---|---|---|---|---|---|---|---|---|---|
| **S5** | 125 | 47% | 995 | -35.7 | -38.2 | -0.06 | 0.91 | -0.1 | +34.4 (+0.6) |
| compra | 72 | 43% | 995 | -91.2 | -93.8 | -0.09 | 0.79 | -0.7 | +62.8 (+1.2) |
| venda | 53 | 53% | 995 | +39.7 | +37.2 | -0.01 | 1.09 | +0.6 | -4.2 (+0.2) |
| com volumão na ponta | 42 | 55% | 1082 | +79.9 | +77.4 | +0.05 | 1.20 | +0.6 | -29.0 (-0.2) |
| sem volumão na ponta | 83 | 43% | 940 | -94.2 | -96.7 | -0.11 | 0.78 | -1.1 | +66.5 (+1.4) |
| V no mesmo dia | 86 | 42% | 902 | -102.3 | -104.8 | -0.12 | 0.75 | -1.2 | +48.1 (+0.9) |
| V de dois dias ou mais | 39 | 59% | 1540 | +111.2 | +108.7 | +0.09 | 1.24 | +0.6 | +4.1 (+0.0) |
| risco até 995 pts | 63 | 44% | 745 | -23.1 | -25.6 | -0.09 | 0.93 | -0.2 | -9.8 (-0.3) |
| risco acima de 995 pts | 62 | 50% | 1438 | -48.5 | -51.0 | -0.02 | 0.90 | +0.2 | +79.4 (+1.6) |

Pelo total de cada dia: Sharpe -0.66, t -0.5. Saídas: fim do dia 35%, stop 33%, alvo 32%.

| Comparação | Operações | Risco mediano | Acerto | Líquido (pts) | Líquido (R) | 30 min sem stop |
|---|---|---|---|---|---|---|
| Hora sorteada | 125 | 995 | 48% (41% a 58%); superado em 41% | -20.7 (-166.9 a +141.4); superado em 42% | -0.03 (-0.18 a +0.13); superado em 38% | -8.9 (-96.7 a +93.1); superado em 80% |

### Alvo 2:1

| Grupo | Operações | Acerto | Risco mediano | Bruto (pts) | Líquido (pts) | Líquido (R) | Fator de lucro | t (dias) | 30 min sem stop (t) |
|---|---|---|---|---|---|---|---|---|---|
| **S5** | 116 | 49% | 1072 | +122.6 | +120.1 | +0.14 | 1.29 | +1.4 | +36.2 (+1.0) |
| compra | 68 | 46% | 1058 | +111.5 | +109.0 | +0.14 | 1.25 | +0.9 | +53.9 (+1.0) |
| venda | 48 | 54% | 1082 | +138.3 | +135.8 | +0.13 | 1.34 | +1.2 | +11.2 (+0.4) |
| com volumão na ponta | 41 | 51% | 1090 | +179.8 | +177.3 | +0.20 | 1.43 | +1.0 | -30.9 (-0.2) |
| sem volumão na ponta | 75 | 48% | 965 | +91.4 | +88.9 | +0.10 | 1.21 | +0.6 | +72.9 (+1.6) |
| V no mesmo dia | 77 | 45% | 905 | +98.6 | +96.1 | +0.13 | 1.24 | +0.8 | +52.5 (+1.3) |
| V de dois dias ou mais | 39 | 56% | 1540 | +170.0 | +167.5 | +0.15 | 1.37 | +0.8 | +4.1 (+0.0) |
| risco até 1072 pts | 58 | 47% | 765 | +200.6 | +198.1 | +0.22 | 1.58 | +1.5 | -16.0 (-0.1) |
| risco acima de 1072 pts | 58 | 52% | 1448 | +44.7 | +42.2 | +0.06 | 1.09 | +0.7 | +88.5 (+1.5) |

Pelo total de cada dia: Sharpe 1.60, t +1.2. Saídas: fim do dia 51%, stop 32%, alvo 17%.

| Comparação | Operações | Risco mediano | Acerto | Líquido (pts) | Líquido (R) | 30 min sem stop |
|---|---|---|---|---|---|---|
| Hora sorteada | 116 | 1072 | 44% (37% a 52%); superado em 80% | +27.8 (-140.6 a +177.6); superado em 83% | +0.02 (-0.14 a +0.19); superado em 89% | +0.7 (-80.4 a +99.6); superado em 73% |

## WIN M5 · 2023-03-28 → 2026-02-04 (704 dias)

### Alvo 1:1

| Grupo | Operações | Acerto | Risco mediano | Bruto (pts) | Líquido (pts) | Líquido (R) | Fator de lucro | t (dias) | 30 min sem stop (t) |
|---|---|---|---|---|---|---|---|---|---|
| **S5** | 160 | 51% | 1272 | +54.5 | +52.0 | +0.04 | 1.20 | +0.9 | -17.9 (-0.7) |
| compra | 82 | 54% | 1328 | +103.7 | +101.2 | +0.11 | 1.41 | +1.2 | -15.0 (-0.4) |
| venda | 78 | 47% | 1188 | +2.8 | +0.3 | -0.03 | 1.00 | +0.0 | -20.9 (-0.7) |
| com volumão na ponta | 66 | 47% | 1332 | +7.3 | +4.8 | +0.03 | 1.02 | +0.1 | -27.0 (-0.7) |
| sem volumão na ponta | 94 | 53% | 1218 | +87.7 | +85.2 | +0.05 | 1.31 | +1.0 | -11.4 (-0.4) |
| V no mesmo dia | 2 | 50% | 1242 | -490.0 | -492.5 | -0.46 | 0.11 | +0.0 | -60.0 (+0.0) |
| V de dois dias ou mais | 158 | 51% | 1272 | +61.4 | +58.9 | +0.05 | 1.23 | +1.0 | -17.3 (-0.7) |
| risco até 1272 pts | 80 | 50% | 942 | +3.1 | +0.6 | +0.02 | 1.00 | +0.0 | +7.2 (+0.2) |
| risco acima de 1272 pts | 80 | 51% | 1615 | +105.9 | +103.4 | +0.07 | 1.39 | +1.1 | -42.9 (-1.2) |
| ano 2023 | 45 | 56% | 1250 | +62.7 | +60.2 | +0.06 | 1.23 | +0.5 | +5.8 (+0.1) |
| ano 2024 | 60 | 48% | 1112 | +38.5 | +36.0 | +0.04 | 1.15 | +0.4 | -51.2 (-1.4) |
| ano 2025 | 49 | 49% | 1370 | +69.9 | +67.4 | +0.02 | 1.24 | +0.6 | -12.0 (-0.2) |
| ano 2026 | 6 | 50% | 2145 | +28.3 | +25.8 | +0.09 | 1.11 | +0.1 | +90.0 (+0.6) |

Pelo total de cada dia: Sharpe 0.54, t +0.9. Saídas: fim do dia 77%, alvo 13%, stop 10%.

| Comparação | Operações | Risco mediano | Acerto | Líquido (pts) | Líquido (R) | 30 min sem stop |
|---|---|---|---|---|---|---|
| Hora sorteada | 160 | 1272 | 50% (42% a 56%); superado em 55% | -4.0 (-104.7 a +85.6); superado em 81% | -0.00 (-0.10 a +0.08); superado em 79% | -2.4 (-34.8 a +41.1); superado em 28% |

### Alvo 2:1

| Grupo | Operações | Acerto | Risco mediano | Bruto (pts) | Líquido (pts) | Líquido (R) | Fator de lucro | t (dias) | 30 min sem stop (t) |
|---|---|---|---|---|---|---|---|---|---|
| **S5** | 160 | 50% | 1272 | +42.4 | +39.9 | +0.04 | 1.15 | +0.7 | -17.9 (-0.7) |
| compra | 82 | 52% | 1328 | +91.3 | +88.8 | +0.11 | 1.34 | +1.0 | -15.0 (-0.4) |
| venda | 78 | 47% | 1188 | -9.0 | -11.5 | -0.04 | 0.96 | -0.1 | -20.9 (-0.7) |
| com volumão na ponta | 66 | 45% | 1332 | -23.9 | -26.4 | +0.01 | 0.90 | -0.3 | -27.0 (-0.7) |
| sem volumão na ponta | 94 | 53% | 1218 | +89.0 | +86.5 | +0.06 | 1.32 | +1.0 | -11.4 (-0.4) |
| V no mesmo dia | 2 | 50% | 1242 | -490.0 | -492.5 | -0.46 | 0.11 | +0.0 | -60.0 (+0.0) |
| V de dois dias ou mais | 158 | 50% | 1272 | +49.2 | +46.7 | +0.04 | 1.18 | +0.8 | -17.3 (-0.7) |
| risco até 1272 pts | 80 | 50% | 942 | +14.3 | +11.8 | +0.03 | 1.05 | +0.2 | +7.2 (+0.2) |
| risco acima de 1272 pts | 80 | 50% | 1615 | +70.6 | +68.1 | +0.05 | 1.24 | +0.7 | -42.9 (-1.2) |
| ano 2023 | 45 | 56% | 1250 | +33.3 | +30.8 | +0.03 | 1.12 | +0.3 | +5.8 (+0.1) |
| ano 2024 | 60 | 48% | 1112 | +44.1 | +41.6 | +0.05 | 1.17 | +0.5 | -51.2 (-1.4) |
| ano 2025 | 49 | 47% | 1370 | +31.9 | +29.4 | +0.00 | 1.10 | +0.2 | -12.0 (-0.2) |
| ano 2026 | 6 | 50% | 2145 | +180.0 | +177.5 | +0.26 | 1.73 | +0.5 | +90.0 (+0.6) |

Pelo total de cada dia: Sharpe 0.40, t +0.7. Saídas: fim do dia 88%, stop 10%, alvo 2%.

| Comparação | Operações | Risco mediano | Acerto | Líquido (pts) | Líquido (R) | 30 min sem stop |
|---|---|---|---|---|---|---|
| Hora sorteada | 160 | 1272 | 48% (41% a 55%); superado em 67% | -2.3 (-96.5 a +110.6); superado em 75% | -0.00 (-0.09 a +0.08); superado em 79% | -8.3 (-42.8 a +29.8); superado em 36% |
