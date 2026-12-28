# Setup S4: defesa na VWAP ancorada no volumão

Gerado em 2026-12-27T16:32:58. Holdout não usado. Regras fixadas antes de rodar (ver `setup_s4.py`).

- **R:** o risco, distância da entrada ao stop.
- **Candle comum:** mesma regra com a VWAP nascendo em candles de volume normal, nos mesmos horários.
- **Hora sorteada:** mesmo minuto do relógio, lado e stop, em um dia sorteado.
- Cada comparação foi sorteada 100 vezes: média (faixa de 90%) e em quantos sorteios o setup foi melhor. Só acima de ~95% chama atenção.
- **t (dias):** acima de ~2 é difícil ser acaso.

## WIN M1 · 2026-02-10 → 2026-09-03 (136 dias)

2997 volumões → 762 com reteste válido → 391 seguraram (51%) → 352 operações (alvo 1:1).
Em candles comuns a VWAP segurou 55% (faixa 52% a 58%).

### Alvo 1:1

| Grupo | Operações | Acerto | Risco mediano | Bruto (pts) | Líquido (pts) | Líquido (R) | Fator de lucro | t (dias) | 30 min sem stop (t) |
|---|---|---|---|---|---|---|---|---|---|
| **S4** | 352 | 51% | 230 | +10.2 | +7.7 | -0.03 | 1.05 | -0.5 | -27.8 (-1.4) |
| compra | 181 | 47% | 225 | -9.6 | -12.1 | -0.10 | 0.92 | -0.7 | -24.6 (-0.6) |
| venda | 171 | 54% | 230 | +31.2 | +28.7 | +0.04 | 1.22 | +0.4 | -31.2 (-1.2) |
| volumão laranja | 299 | 51% | 230 | +11.1 | +8.6 | -0.03 | 1.06 | -0.6 | -38.5 (-1.5) |
| volumão vermelho | 53 | 51% | 220 | +5.1 | +2.6 | -0.02 | 1.02 | -0.1 | +32.5 (+0.5) |
| volumão antes das 10h | 53 | 55% | 315 | +22.1 | +19.6 | +0.03 | 1.11 | +0.3 | -56.9 (-0.6) |
| volumão 10h em diante | 299 | 50% | 220 | +8.1 | +5.6 | -0.04 | 1.04 | -0.2 | -22.6 (-0.7) |
| entrada 10h-12h59 | 130 | 55% | 375 | +51.2 | +48.7 | +0.06 | 1.28 | +1.1 | -64.5 (-1.4) |
| entrada 13h em diante | 222 | 48% | 180 | -13.8 | -16.3 | -0.08 | 0.86 | -1.3 | -6.3 (-0.6) |
| espera até 30 min | 310 | 50% | 220 | +11.6 | +9.1 | -0.05 | 1.07 | -0.1 | -34.7 (-1.2) |
| espera acima de 30 min | 42 | 57% | 448 | +0.1 | -2.4 | +0.11 | 0.99 | -0.1 | +23.5 (-0.0) |
| risco até 230 pts | 184 | 48% | 145 | -10.3 | -12.8 | -0.09 | 0.84 | -1.9 | -53.2 (-1.9) |
| risco acima de 230 pts | 168 | 53% | 388 | +32.7 | +30.2 | +0.04 | 1.15 | +0.7 | +0.0 (-0.2) |

| Comparação | Operações | Risco mediano | Acerto | Líquido (pts) | Líquido (R) | 30 min sem stop |
|---|---|---|---|---|---|---|
| Candle comum | 286 | 177 | 46% (42% a 50%); superado em 97% | -25.9 (-49.7 a +0.2); superado em 98% | -0.15 (-0.24 a -0.08); superado em 99% | -3.9 (-46.0 a +34.6); superado em 13% |
| Hora sorteada | 352 | 230 | 48% (43% a 52%); superado em 76% | -13.7 (-44.2 a +11.1); superado em 91% | -0.08 (-0.19 a -0.00); superado em 84% | -4.7 (-43.5 a +38.2); superado em 19% |

### Alvo 2:1

| Grupo | Operações | Acerto | Risco mediano | Bruto (pts) | Líquido (pts) | Líquido (R) | Fator de lucro | t (dias) | 30 min sem stop (t) |
|---|---|---|---|---|---|---|---|---|---|
| **S4** | 312 | 36% | 238 | +11.5 | +9.0 | -0.02 | 1.05 | +0.3 | -32.3 (-1.0) |
| compra | 160 | 31% | 238 | -21.7 | -24.2 | -0.13 | 0.88 | -0.2 | -32.1 (-0.8) |
| venda | 152 | 40% | 238 | +46.5 | +44.0 | +0.10 | 1.25 | +1.0 | -32.5 (-1.0) |
| volumão laranja | 270 | 36% | 240 | +11.8 | +9.3 | -0.02 | 1.05 | +0.2 | -42.1 (-1.2) |
| volumão vermelho | 42 | 33% | 202 | +9.6 | +7.1 | -0.04 | 1.04 | -0.0 | +31.1 (+0.5) |
| volumão antes das 10h | 53 | 38% | 315 | +78.9 | +76.4 | +0.03 | 1.35 | +0.8 | -56.9 (-0.6) |
| volumão 10h em diante | 259 | 35% | 230 | -2.2 | -4.7 | -0.03 | 0.97 | +0.4 | -27.2 (-0.1) |
| entrada 10h-12h59 | 125 | 38% | 375 | +64.1 | +61.6 | +0.05 | 1.26 | +0.9 | -58.4 (-1.2) |
| entrada 13h em diante | 187 | 34% | 185 | -23.6 | -26.1 | -0.07 | 0.83 | -0.8 | -14.8 (-0.4) |
| espera até 30 min | 270 | 35% | 225 | +7.3 | +4.8 | -0.03 | 1.03 | +0.4 | -40.9 (-0.9) |
| espera acima de 30 min | 42 | 40% | 448 | +38.9 | +36.4 | +0.06 | 1.15 | +0.3 | +23.5 (-0.0) |
| risco até 238 pts | 156 | 35% | 145 | -11.0 | -13.5 | -0.06 | 0.87 | -1.4 | -72.1 (-2.1) |
| risco acima de 238 pts | 156 | 37% | 405 | +34.1 | +31.6 | +0.02 | 1.12 | +0.1 | +7.5 (+0.0) |

| Comparação | Operações | Risco mediano | Acerto | Líquido (pts) | Líquido (R) | 30 min sem stop |
|---|---|---|---|---|---|---|
| Candle comum | 271 | 181 | 32% (28% a 37%); superado em 89% | -22.3 (-59.0 a +14.0); superado em 93% | -0.15 (-0.27 a -0.02); superado em 94% | -3.9 (-48.8 a +33.4); superado em 13% |
| Hora sorteada | 312 | 238 | 35% (30% a 38%); superado em 60% | -14.2 (-56.8 a +34.7); superado em 81% | -0.09 (-0.21 a +0.02); superado em 80% | -7.9 (-49.1 a +34.2); superado em 21% |

## WIN M5 · 2023-03-28 → 2026-02-04 (704 dias)

4440 volumões → 3243 com reteste válido → 1976 seguraram (61%) → 1264 operações (alvo 1:1).
Em candles comuns a VWAP segurou 54% (faixa 52% a 57%).

### Alvo 1:1

| Grupo | Operações | Acerto | Risco mediano | Bruto (pts) | Líquido (pts) | Líquido (R) | Fator de lucro | t (dias) | 30 min sem stop (t) |
|---|---|---|---|---|---|---|---|---|---|
| **S4** | 1264 | 49% | 360 | -4.2 | -6.7 | -0.02 | 0.97 | -0.1 | -6.4 (-0.1) |
| compra | 638 | 50% | 370 | +0.5 | -2.0 | -0.02 | 0.99 | -1.0 | -6.6 (-3.0) |
| venda | 626 | 49% | 350 | -9.1 | -11.6 | -0.01 | 0.94 | -1.9 | -6.1 (-2.6) |
| volumão laranja | 1058 | 48% | 350 | -10.7 | -13.2 | -0.03 | 0.93 | -0.4 | -4.6 (+0.3) |
| volumão vermelho | 206 | 54% | 422 | +28.7 | +26.2 | +0.05 | 1.13 | +0.4 | -15.2 (-0.7) |
| volumão antes das 10h | 249 | 47% | 295 | +0.9 | -1.6 | -0.05 | 0.99 | -0.1 | +3.4 (+0.1) |
| volumão 10h em diante | 1015 | 50% | 375 | -5.5 | -8.0 | -0.01 | 0.96 | -0.3 | -8.7 (-0.5) |
| entrada 10h-12h59 | 1220 | 49% | 355 | -5.8 | -8.3 | -0.02 | 0.96 | -0.3 | -4.8 (-0.2) |
| entrada 13h em diante | 44 | 52% | 425 | +39.2 | +36.7 | +0.00 | 1.19 | +0.4 | -50.2 (-0.6) |
| espera até 30 min | 1126 | 50% | 360 | -2.5 | -5.0 | -0.01 | 0.97 | +0.0 | -6.7 (-0.2) |
| espera acima de 30 min | 138 | 45% | 322 | -18.7 | -21.2 | -0.07 | 0.89 | -0.6 | -3.8 (-0.1) |
| risco até 360 pts | 642 | 49% | 265 | -3.5 | -6.0 | -0.02 | 0.96 | -0.6 | -2.8 (-0.4) |
| risco acima de 360 pts | 622 | 50% | 490 | -5.0 | -7.5 | -0.01 | 0.97 | -0.1 | -10.0 (-0.3) |
| ano 2023 | 287 | 45% | 375 | -29.4 | -31.9 | -0.11 | 0.85 | -1.2 | -29.2 (-1.0) |
| ano 2024 | 459 | 50% | 325 | -11.7 | -14.2 | -0.01 | 0.92 | -1.2 | +0.6 (-0.5) |
| ano 2025 | 482 | 51% | 380 | +20.2 | +17.7 | +0.03 | 1.09 | +1.8 | -5.6 (+0.7) |
| ano 2026 | 36 | 53% | 450 | -36.1 | -38.6 | -0.01 | 0.85 | +0.3 | +77.5 (+0.7) |

| Comparação | Operações | Risco mediano | Acerto | Líquido (pts) | Líquido (R) | 30 min sem stop |
|---|---|---|---|---|---|---|
| Candle comum | 344 | 202 | 44% (41% a 47%); superado em 97% | -19.2 (-40.0 a -1.3); superado em 83% | -0.13 (-0.20 a -0.06); superado em 96% | -2.7 (-25.4 a +20.7); superado em 37% |
| Hora sorteada | 1264 | 360 | 48% (46% a 51%); superado em 76% | -9.4 (-27.2 a +9.4); superado em 59% | -0.03 (-0.08 a +0.02); superado em 73% | -2.4 (-21.5 a +14.8); superado em 40% |

### Alvo 2:1

| Grupo | Operações | Acerto | Risco mediano | Bruto (pts) | Líquido (pts) | Líquido (R) | Fator de lucro | t (dias) | 30 min sem stop (t) |
|---|---|---|---|---|---|---|---|---|---|
| **S4** | 1091 | 38% | 355 | +18.0 | +15.5 | +0.03 | 1.07 | +2.2 | -9.1 (+1.5) |
| compra | 554 | 40% | 365 | +32.8 | +30.3 | +0.06 | 1.13 | +0.9 | -10.6 (-1.7) |
| venda | 537 | 36% | 350 | +2.7 | +0.2 | +0.00 | 1.00 | -0.3 | -7.5 (-1.3) |
| volumão laranja | 925 | 38% | 345 | +17.1 | +14.6 | +0.04 | 1.07 | +1.9 | -3.0 (+1.6) |
| volumão vermelho | 166 | 40% | 420 | +22.7 | +20.2 | -0.01 | 1.08 | +0.5 | -42.9 (-1.2) |
| volumão antes das 10h | 249 | 35% | 295 | -2.1 | -4.6 | -0.03 | 0.98 | -0.2 | +3.4 (+0.1) |
| volumão 10h em diante | 842 | 39% | 372 | +23.9 | +21.4 | +0.05 | 1.09 | +2.2 | -12.8 (+0.8) |
| entrada 10h-12h59 | 1053 | 38% | 350 | +15.8 | +13.3 | +0.04 | 1.06 | +2.0 | -7.5 (+1.5) |
| entrada 13h em diante | 38 | 42% | 415 | +78.0 | +75.5 | -0.03 | 1.32 | +0.6 | -54.3 (-0.5) |
| espera até 30 min | 953 | 39% | 355 | +21.2 | +18.7 | +0.04 | 1.08 | +2.3 | -9.9 (+1.3) |
| espera acima de 30 min | 138 | 35% | 322 | -4.5 | -7.0 | -0.01 | 0.97 | -0.2 | -3.8 (-0.1) |
| risco até 355 pts | 554 | 35% | 260 | +8.0 | +5.5 | +0.02 | 1.03 | +0.5 | -1.6 (-0.1) |
| risco acima de 355 pts | 537 | 42% | 495 | +28.3 | +25.8 | +0.04 | 1.09 | +1.8 | -16.9 (+0.5) |
| ano 2023 | 252 | 36% | 375 | -4.5 | -7.0 | -0.06 | 0.97 | +0.3 | -35.6 (-0.3) |
| ano 2024 | 397 | 37% | 315 | -15.8 | -18.3 | -0.01 | 0.92 | -0.3 | -10.8 (+0.3) |
| ano 2025 | 413 | 41% | 370 | +63.4 | +60.9 | +0.13 | 1.26 | +3.0 | +4.7 (+1.9) |
| ano 2026 | 29 | 41% | 455 | +28.3 | +25.8 | +0.06 | 1.09 | +0.8 | +47.2 (+0.9) |

| Comparação | Operações | Risco mediano | Acerto | Líquido (pts) | Líquido (R) | 30 min sem stop |
|---|---|---|---|---|---|---|
| Candle comum | 334 | 201 | 32% (29% a 36%); superado em 99% | -15.9 (-41.8 a +11.1); superado em 97% | -0.11 (-0.21 a -0.00); superado em 98% | -4.7 (-28.9 a +20.0); superado em 37% |
| Hora sorteada | 1091 | 355 | 37% (34% a 39%); superado em 86% | -4.5 (-26.9 a +18.8); superado em 92% | -0.02 (-0.08 a +0.03); superado em 99% | -5.0 (-25.0 a +14.1); superado em 38% |
