# Setup S4: defesa na VWAP ancorada no volumão

Gerado em 2026-12-27T17:44:26. Holdout não usado. Regras em `setup_s4.py`. Entradas das 10:00 às 16:00. Stop fixo de 100 pontos e alvo de 400.

- **R:** o risco, distância da entrada ao stop.
- **Candle comum:** mesma regra com a VWAP nascendo em candles de volume normal, nos mesmos horários.
- **Hora sorteada:** mesmo minuto do relógio, lado e stop, em um dia sorteado.
- Cada comparação foi sorteada 100 vezes: média (faixa de 90%) e em quantos sorteios o setup foi melhor. Só acima de ~95% chama atenção.
- **t (dias):** usa a média das operações de cada dia; acima de ~2 é difícil ser acaso.

## WIN M1 · 2026-02-10 → 2026-09-03 (136 dias)

2997 volumões → 594 com reteste válido → 302 seguraram (51%) → 287 operações.
Em candles comuns a VWAP segurou 55% (faixa 51% a 58%).

### Alvo 4:1

| Grupo | Operações | Acerto | Risco mediano | Bruto (pts) | Líquido (pts) | Líquido (R) | Fator de lucro | t (dias) | 30 min sem stop (t) |
|---|---|---|---|---|---|---|---|---|---|
| **S4** | 287 | 20% | 100 | -8.4 | -10.9 | -0.11 | 0.88 | -1.2 | -12.0 (-0.1) |
| compra | 146 | 21% | 100 | -4.8 | -7.3 | -0.07 | 0.92 | -0.1 | -16.2 (-0.3) |
| venda | 141 | 19% | 100 | -12.1 | -14.6 | -0.15 | 0.84 | -0.9 | -7.7 (-0.6) |
| volumão laranja | 248 | 19% | 100 | -15.0 | -17.5 | -0.18 | 0.81 | -1.4 | -20.7 (-0.4) |
| volumão vermelho | 39 | 28% | 100 | +33.8 | +31.3 | +0.31 | 1.39 | +1.1 | +43.2 (+0.6) |
| volumão antes das 10h | 56 | 21% | 100 | -2.9 | -5.4 | -0.05 | 0.94 | -0.2 | -13.7 (-0.1) |
| volumão 10h em diante | 231 | 20% | 100 | -9.7 | -12.2 | -0.12 | 0.86 | -1.0 | -11.6 (+0.0) |
| entrada 10h-12h59 | 137 | 20% | 100 | -11.7 | -14.2 | -0.14 | 0.85 | -1.0 | -41.1 (-1.1) |
| entrada 13h em diante | 150 | 21% | 100 | -5.3 | -7.8 | -0.08 | 0.91 | -0.5 | +14.5 (+0.4) |
| espera até 30 min | 247 | 18% | 100 | -18.1 | -20.6 | -0.21 | 0.77 | -1.5 | -29.6 (-0.7) |
| espera acima de 30 min | 40 | 32% | 100 | +51.9 | +49.4 | +0.49 | 1.62 | +0.8 | +96.9 (+0.8) |
| risco até 100 pts | 287 | 20% | 100 | -8.4 | -10.9 | -0.11 | 0.88 | -1.2 | -12.0 (-0.1) |
| risco acima de 100 pts | 0 | | | | | | | | |

Pelo total de cada dia: Sharpe -1.11, t -0.8 (é o t que vale para o bolso).

| Comparação | Operações | Risco mediano | Acerto | Líquido (pts) | Líquido (R) | 30 min sem stop |
|---|---|---|---|---|---|---|
| Candle comum | 251 | 100 | 18% (14% a 22%); superado em 84% | -21.8 (-40.7 a -3.8); superado em 81% | -0.22 (-0.41 a -0.04); superado em 81% | -7.1 (-49.3 a +35.6); superado em 46% |
| Hora sorteada | 287 | 100 | 20% (16% a 24%); superado em 57% | -14.5 (-34.9 a +4.7); superado em 59% | -0.14 (-0.35 a +0.05); superado em 59% | -8.6 (-67.1 a +46.6); superado em 47% |

## WIN M5 · 2023-03-28 → 2026-02-04 (704 dias)

4440 volumões → 3205 com reteste válido → 1953 seguraram (61%) → 1609 operações.
Em candles comuns a VWAP segurou 54% (faixa 51% a 56%).

### Alvo 4:1

| Grupo | Operações | Acerto | Risco mediano | Bruto (pts) | Líquido (pts) | Líquido (R) | Fator de lucro | t (dias) | 30 min sem stop (t) |
|---|---|---|---|---|---|---|---|---|---|
| **S4** | 1609 | 18% | 100 | -12.2 | -14.7 | -0.15 | 0.83 | -1.0 | -2.9 (+0.3) |
| compra | 800 | 19% | 100 | -7.9 | -10.4 | -0.10 | 0.88 | -1.5 | -2.8 (-3.0) |
| venda | 809 | 17% | 100 | -16.4 | -18.9 | -0.19 | 0.79 | -3.6 | -2.9 (-2.9) |
| volumão laranja | 1340 | 18% | 100 | -13.7 | -16.2 | -0.16 | 0.82 | -1.4 | -3.5 (+0.5) |
| volumão vermelho | 269 | 20% | 100 | -4.5 | -7.0 | -0.07 | 0.92 | -0.4 | +0.4 (+0.4) |
| volumão antes das 10h | 254 | 18% | 100 | -15.3 | -17.8 | -0.18 | 0.80 | -1.3 | +3.0 (+0.1) |
| volumão 10h em diante | 1355 | 18% | 100 | -11.6 | -14.1 | -0.14 | 0.84 | -0.8 | -4.0 (+0.1) |
| entrada 10h-12h59 | 1581 | 18% | 100 | -11.2 | -13.7 | -0.14 | 0.84 | -0.8 | -3.9 (+0.1) |
| entrada 13h em diante | 28 | 7% | 100 | -68.9 | -71.4 | -0.71 | 0.28 | -2.1 | +55.5 (+0.1) |
| espera até 30 min | 1470 | 18% | 100 | -11.7 | -14.2 | -0.14 | 0.84 | -0.7 | -2.6 (+0.1) |
| espera acima de 30 min | 139 | 17% | 100 | -17.4 | -19.9 | -0.20 | 0.78 | -1.2 | -5.1 (-0.1) |
| risco até 100 pts | 1609 | 18% | 100 | -12.2 | -14.7 | -0.15 | 0.83 | -1.0 | -2.9 (+0.3) |
| risco acima de 100 pts | 0 | | | | | | | | |
| ano 2023 | 358 | 17% | 100 | -16.6 | -19.1 | -0.19 | 0.79 | -2.1 | -25.4 (-0.9) |
| ano 2024 | 561 | 18% | 100 | -12.7 | -15.2 | -0.15 | 0.83 | -0.2 | -6.6 (+0.0) |
| ano 2025 | 642 | 19% | 100 | -8.8 | -11.3 | -0.11 | 0.87 | +0.3 | +9.5 (+0.9) |
| ano 2026 | 48 | 17% | 100 | -18.8 | -21.2 | -0.21 | 0.76 | -0.5 | +43.6 (+0.7) |

Pelo total de cada dia: Sharpe -1.74, t -2.9 (é o t que vale para o bolso).

| Comparação | Operações | Risco mediano | Acerto | Líquido (pts) | Líquido (R) | 30 min sem stop |
|---|---|---|---|---|---|---|
| Candle comum | 342 | 100 | 16% (13% a 19%); superado em 85% | -24.4 (-39.7 a -10.2); superado em 85% | -0.24 (-0.40 a -0.10); superado em 85% | -2.7 (-26.9 a +23.4); superado em 47% |
| Hora sorteada | 1609 | 100 | 19% (17% a 21%); superado em 23% | -11.8 (-21.8 a -2.7); superado em 29% | -0.12 (-0.22 a -0.03); superado em 29% | -5.5 (-17.6 a +9.0); superado em 64% |
