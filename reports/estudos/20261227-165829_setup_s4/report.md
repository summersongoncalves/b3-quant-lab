# Setup S4: defesa na VWAP ancorada no volumão

Gerado em 2026-12-27T16:58:29. Holdout não usado. Regras em `setup_s4.py`. Entradas das 10:00 às 16:00.

- **R:** o risco, distância da entrada ao stop.
- **Candle comum:** mesma regra com a VWAP nascendo em candles de volume normal, nos mesmos horários.
- **Hora sorteada:** mesmo minuto do relógio, lado e stop, em um dia sorteado.
- Cada comparação foi sorteada 100 vezes: média (faixa de 90%) e em quantos sorteios o setup foi melhor. Só acima de ~95% chama atenção.
- **t (dias):** acima de ~2 é difícil ser acaso.

## WIN M1 · 2026-02-10 → 2026-09-03 (136 dias)

2997 volumões → 594 com reteste válido → 302 seguraram (51%) → 275 operações (alvo 1:1).
Em candles comuns a VWAP segurou 55% (faixa 51% a 58%).

### Alvo 1:1

| Grupo | Operações | Acerto | Risco mediano | Bruto (pts) | Líquido (pts) | Líquido (R) | Fator de lucro | t (dias) | 30 min sem stop (t) |
|---|---|---|---|---|---|---|---|---|---|
| **S4** | 275 | 53% | 250 | +26.5 | +24.0 | +0.02 | 1.16 | +0.3 | -25.2 (-0.9) |
| compra | 141 | 49% | 240 | +4.1 | +1.6 | -0.06 | 1.01 | +0.1 | -20.0 (-0.4) |
| venda | 134 | 57% | 260 | +50.1 | +47.6 | +0.09 | 1.34 | +1.1 | -30.7 (-1.1) |
| volumão laranja | 233 | 53% | 260 | +31.1 | +28.6 | +0.03 | 1.19 | +0.1 | -36.4 (-1.3) |
| volumão vermelho | 42 | 50% | 220 | +0.8 | -1.7 | -0.04 | 0.99 | +0.1 | +37.3 (+0.5) |
| volumão antes das 10h | 53 | 55% | 315 | +22.1 | +19.6 | +0.03 | 1.11 | +0.3 | -56.9 (-0.6) |
| volumão 10h em diante | 222 | 52% | 240 | +27.6 | +25.1 | +0.01 | 1.18 | +0.7 | -17.6 (-0.5) |
| entrada 10h-12h59 | 130 | 55% | 375 | +51.2 | +48.7 | +0.06 | 1.28 | +1.1 | -64.5 (-1.4) |
| entrada 13h em diante | 145 | 51% | 205 | +4.3 | +1.8 | -0.02 | 1.02 | -0.3 | +10.1 (+0.2) |
| espera até 30 min | 239 | 52% | 240 | +29.5 | +27.0 | +0.00 | 1.20 | +0.9 | -33.8 (-0.9) |
| espera acima de 30 min | 36 | 58% | 440 | +6.9 | +4.4 | +0.12 | 1.02 | -0.1 | +32.2 (+0.2) |
| risco até 250 pts | 139 | 50% | 155 | -3.1 | -5.6 | -0.05 | 0.93 | -1.6 | -70.5 (-2.1) |
| risco acima de 250 pts | 136 | 55% | 438 | +56.8 | +54.3 | +0.09 | 1.26 | +1.2 | +21.1 (+0.6) |

| Comparação | Operações | Risco mediano | Acerto | Líquido (pts) | Líquido (R) | 30 min sem stop |
|---|---|---|---|---|---|---|
| Candle comum | 224 | 193 | 46% (41% a 51%); superado em 97% | -26.4 (-62.8 a +1.8); superado em 98% | -0.15 (-0.24 a -0.04); superado em 99% | -2.0 (-53.2 a +44.3); superado em 22% |
| Hora sorteada | 275 | 250 | 49% (44% a 53%); superado em 86% | -13.4 (-56.7 a +28.0); superado em 94% | -0.07 (-0.18 a +0.02); superado em 92% | -2.5 (-50.2 a +47.9); superado em 28% |

### Alvo 2:1

| Grupo | Operações | Acerto | Risco mediano | Bruto (pts) | Líquido (pts) | Líquido (R) | Fator de lucro | t (dias) | 30 min sem stop (t) |
|---|---|---|---|---|---|---|---|---|---|
| **S4** | 247 | 36% | 260 | +30.1 | +27.6 | +0.02 | 1.14 | +0.5 | -23.5 (-0.5) |
| compra | 123 | 32% | 260 | -9.7 | -12.2 | -0.11 | 0.94 | +0.1 | -25.4 (-0.4) |
| venda | 124 | 41% | 265 | +69.6 | +67.1 | +0.15 | 1.35 | +1.1 | -21.7 (-0.9) |
| volumão laranja | 212 | 36% | 265 | +29.5 | +27.0 | +0.01 | 1.13 | +0.3 | -37.0 (-0.8) |
| volumão vermelho | 35 | 37% | 220 | +33.6 | +31.1 | +0.08 | 1.17 | +0.3 | +58.1 (+0.7) |
| volumão antes das 10h | 53 | 38% | 315 | +78.9 | +76.4 | +0.03 | 1.35 | +0.8 | -56.9 (-0.6) |
| volumão 10h em diante | 194 | 36% | 260 | +16.8 | +14.3 | +0.02 | 1.07 | +0.7 | -14.4 (+0.3) |
| entrada 10h-12h59 | 125 | 38% | 375 | +64.1 | +61.6 | +0.05 | 1.26 | +0.9 | -58.4 (-1.2) |
| entrada 13h em diante | 122 | 35% | 220 | -4.8 | -7.3 | -0.01 | 0.96 | +0.1 | +12.2 (+0.4) |
| espera até 30 min | 211 | 36% | 250 | +26.3 | +23.8 | +0.02 | 1.12 | +0.7 | -33.0 (-0.5) |
| espera acima de 30 min | 36 | 39% | 440 | +52.4 | +49.9 | +0.06 | 1.20 | +0.3 | +32.2 (+0.2) |
| risco até 260 pts | 124 | 35% | 165 | -1.4 | -3.9 | -0.03 | 0.97 | -0.7 | -66.5 (-2.1) |
| risco acima de 260 pts | 123 | 37% | 450 | +61.8 | +59.3 | +0.07 | 1.21 | +0.3 | +19.8 (+0.6) |

| Comparação | Operações | Risco mediano | Acerto | Líquido (pts) | Líquido (R) | 30 min sem stop |
|---|---|---|---|---|---|---|
| Candle comum | 215 | 196 | 32% (28% a 37%); superado em 92% | -21.8 (-69.9 a +22.6); superado em 97% | -0.16 (-0.29 a +0.00); superado em 98% | -1.9 (-55.9 a +46.4); superado em 22% |
| Hora sorteada | 247 | 260 | 34% (29% a 41%); superado em 68% | -13.9 (-70.2 a +39.5); superado em 85% | -0.08 (-0.25 a +0.08); superado em 79% | +0.2 (-50.8 a +65.8); superado em 24% |

## WIN M5 · 2023-03-28 → 2026-02-04 (704 dias)

4440 volumões → 3205 com reteste válido → 1953 seguraram (61%) → 1244 operações (alvo 1:1).
Em candles comuns a VWAP segurou 54% (faixa 51% a 56%).

### Alvo 1:1

| Grupo | Operações | Acerto | Risco mediano | Bruto (pts) | Líquido (pts) | Líquido (R) | Fator de lucro | t (dias) | 30 min sem stop (t) |
|---|---|---|---|---|---|---|---|---|---|
| **S4** | 1244 | 49% | 358 | -3.1 | -5.6 | -0.01 | 0.97 | +0.0 | -4.7 (+0.0) |
| compra | 627 | 50% | 370 | +2.8 | +0.3 | -0.02 | 1.00 | -1.0 | -3.9 (-2.9) |
| venda | 617 | 49% | 350 | -9.0 | -11.5 | -0.01 | 0.94 | -1.9 | -5.5 (-2.6) |
| volumão laranja | 1045 | 49% | 350 | -9.2 | -11.7 | -0.03 | 0.94 | -0.3 | -3.3 (+0.4) |
| volumão vermelho | 199 | 53% | 420 | +29.1 | +26.6 | +0.05 | 1.13 | +0.5 | -11.6 (-0.6) |
| volumão antes das 10h | 249 | 47% | 295 | +0.9 | -1.6 | -0.05 | 0.99 | -0.1 | +3.4 (+0.1) |
| volumão 10h em diante | 995 | 50% | 375 | -4.0 | -6.5 | -0.01 | 0.97 | -0.3 | -6.7 (-0.4) |
| entrada 10h-12h59 | 1220 | 49% | 355 | -5.8 | -8.3 | -0.02 | 0.96 | -0.3 | -4.8 (-0.2) |
| entrada 13h em diante | 24 | 58% | 450 | +136.7 | +134.2 | +0.14 | 1.86 | +1.2 | +1.0 (+0.1) |
| espera até 30 min | 1106 | 50% | 360 | -1.1 | -3.6 | -0.01 | 0.98 | +0.1 | -4.8 (-0.1) |
| espera acima de 30 min | 138 | 45% | 322 | -18.7 | -21.2 | -0.07 | 0.89 | -0.6 | -3.8 (-0.1) |
| risco até 358 pts | 622 | 49% | 260 | -2.0 | -4.5 | -0.02 | 0.97 | -0.6 | -0.9 (-0.3) |
| risco acima de 358 pts | 622 | 50% | 485 | -4.1 | -6.6 | -0.01 | 0.97 | -0.0 | -8.4 (-0.2) |
| ano 2023 | 283 | 45% | 375 | -34.7 | -37.2 | -0.12 | 0.83 | -1.3 | -32.8 (-1.0) |
| ano 2024 | 446 | 50% | 325 | -8.2 | -10.7 | +0.00 | 0.94 | -1.1 | +5.4 (-0.4) |
| ano 2025 | 479 | 51% | 380 | +22.9 | +20.4 | +0.03 | 1.11 | +1.9 | -3.7 (+0.8) |
| ano 2026 | 36 | 53% | 450 | -36.1 | -38.6 | -0.01 | 0.85 | +0.3 | +77.5 (+0.7) |

| Comparação | Operações | Risco mediano | Acerto | Líquido (pts) | Líquido (R) | 30 min sem stop |
|---|---|---|---|---|---|---|
| Candle comum | 327 | 207 | 44% (41% a 48%); superado em 98% | -20.1 (-43.0 a -1.4); superado em 88% | -0.13 (-0.19 a -0.05); superado em 96% | -2.3 (-26.6 a +23.6); superado em 40% |
| Hora sorteada | 1244 | 358 | 48% (46% a 50%); superado em 80% | -9.7 (-28.1 a +8.4); superado em 61% | -0.04 (-0.08 a +0.01); superado em 73% | -4.5 (-22.2 a +14.0); superado em 50% |

### Alvo 2:1

| Grupo | Operações | Acerto | Risco mediano | Bruto (pts) | Líquido (pts) | Líquido (R) | Fator de lucro | t (dias) | 30 min sem stop (t) |
|---|---|---|---|---|---|---|---|---|---|
| **S4** | 1074 | 38% | 355 | +19.6 | +17.1 | +0.04 | 1.07 | +2.3 | -6.7 (+1.6) |
| compra | 545 | 40% | 365 | +35.8 | +33.3 | +0.07 | 1.15 | +1.0 | -6.6 (-1.5) |
| venda | 529 | 36% | 350 | +2.9 | +0.4 | +0.00 | 1.00 | -0.3 | -6.8 (-1.3) |
| volumão laranja | 913 | 38% | 345 | +18.3 | +15.8 | +0.05 | 1.07 | +2.0 | -1.6 (+1.7) |
| volumão vermelho | 161 | 39% | 420 | +26.8 | +24.3 | -0.02 | 1.10 | +0.5 | -35.5 (-1.1) |
| volumão antes das 10h | 249 | 35% | 295 | -2.1 | -4.6 | -0.03 | 0.98 | -0.2 | +3.4 (+0.1) |
| volumão 10h em diante | 825 | 39% | 375 | +26.1 | +23.6 | +0.06 | 1.10 | +2.4 | -9.7 (+1.0) |
| entrada 10h-12h59 | 1053 | 38% | 350 | +15.8 | +13.3 | +0.04 | 1.06 | +2.0 | -7.5 (+1.5) |
| entrada 13h em diante | 21 | 43% | 455 | +208.8 | +206.3 | +0.03 | 2.03 | +0.9 | +32.9 (+0.3) |
| espera até 30 min | 936 | 39% | 355 | +23.1 | +20.6 | +0.04 | 1.09 | +2.4 | -7.1 (+1.4) |
| espera acima de 30 min | 138 | 35% | 322 | -4.5 | -7.0 | -0.01 | 0.97 | -0.2 | -3.8 (-0.1) |
| risco até 355 pts | 546 | 35% | 260 | +8.4 | +5.9 | +0.03 | 1.04 | +0.5 | -0.8 (-0.1) |
| risco acima de 355 pts | 528 | 41% | 495 | +31.1 | +28.6 | +0.04 | 1.10 | +1.7 | -12.8 (+0.6) |
| ano 2023 | 249 | 36% | 375 | -11.9 | -14.4 | -0.07 | 0.94 | +0.3 | -37.1 (-0.3) |
| ano 2024 | 386 | 37% | 315 | -10.1 | -12.6 | -0.00 | 0.94 | +0.0 | -5.8 (+0.5) |
| ano 2025 | 410 | 41% | 370 | +66.0 | +63.5 | +0.13 | 1.28 | +3.0 | +7.1 (+2.0) |
| ano 2026 | 29 | 41% | 455 | +28.3 | +25.8 | +0.06 | 1.09 | +0.8 | +47.2 (+0.9) |

| Comparação | Operações | Risco mediano | Acerto | Líquido (pts) | Líquido (R) | 30 min sem stop |
|---|---|---|---|---|---|---|
| Candle comum | 318 | 206 | 32% (28% a 35%); superado em 100% | -16.8 (-42.6 a +9.0); superado em 98% | -0.12 (-0.22 a -0.01); superado em 98% | -4.4 (-28.8 a +19.7); superado em 44% |
| Hora sorteada | 1074 | 355 | 36% (34% a 39%); superado em 91% | -4.6 (-30.2 a +21.5); superado em 91% | -0.03 (-0.09 a +0.04); superado em 94% | -6.0 (-24.9 a +12.3); superado em 44% |
