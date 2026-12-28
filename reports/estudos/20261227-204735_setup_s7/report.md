# Setup S7: inside bar no recuo da tendência

Gerado em 2026-12-27T20:47:35. Holdout não usado. Regras e critério em `setup_s7.py`, fixados antes de rodar.

**Veredito:** WIN M10 reprovado, WIN M15 reprovado, WDO M10 inconclusivo, WDO M15 inconclusivo.

## WIN M10 · 2023-03-28 → 2026-02-04 (704 dias)

| Grupo | Operações | Acerto | Risco mediano | Bruto (pts) | Líquido (pts) | Líquido (R) | Fator de lucro | t (dias) | 30 min sem stop (t) |
|---|---|---|---|---|---|---|---|---|---|
| **principal** | 52 | 31% | 198 | -20.3 | -22.8 | -0.11 | 0.84 | -0.5 | -22.7 (-0.6) |
| sem zigue-zague | 166 | 32% | 165 | -6.6 | -9.1 | -0.10 | 0.93 | -0.3 | +12.3 (+0.9) |
| literal | 3 | 33% | 170 | -1.7 | -4.2 | -0.04 | 0.96 | -0.0 | +31.7 (+0.4) |
| controle: inside bar sem contexto | 2992 | 32% | 175 | -14.6 | -17.1 | -0.09 | 0.87 | -1.2 | +3.1 (+1.9) |
| principal (otimista) | 51 | 35% | 195 | -3.9 | -6.4 | +0.03 | 0.95 | -0.2 | -21.5 (-0.7) |
| sem zigue-zague (otimista) | 163 | 37% | 160 | +18.8 | +16.3 | +0.06 | 1.14 | +0.8 | +11.6 (+0.9) |
| principal, só compra (o vídeo) | 29 | 28% | 195 | -50.0 | -52.5 | -0.23 | 0.65 | -0.9 | -16.4 (-0.3) |
| principal, só venda | 23 | 35% | 205 | +17.2 | +14.7 | +0.04 | 1.11 | +0.3 | -30.7 (-0.6) |
| principal, ano 2023 | 15 | 40% | 210 | +80.3 | +77.8 | +0.21 | 1.72 | +1.0 | +46.0 (+0.7) |
| principal, ano 2024 | 13 | 38% | 120 | +1.2 | -1.3 | +0.07 | 0.98 | -0.0 | +6.5 (+0.1) |
| principal, ano 2025 | 23 | 22% | 215 | -84.6 | -87.1 | -0.38 | 0.55 | -1.4 | -67.6 (-1.2) |

Pelo total de cada dia: principal: Sharpe -0.31, t -0.5; sem zigue-zague: Sharpe -0.24, t -0.4; literal: Sharpe -0.02, t -0.0; controle: inside bar sem contexto: Sharpe -1.88, t -3.2; principal (otimista): Sharpe -0.09, t -0.1; sem zigue-zague (otimista): Sharpe 0.40, t +0.7.

Principal: total -1185.0 pts, sem os 5 melhores dias -4510.0. Saídas: stop 67%, alvo 29%, fim do dia 4%.

| Hora sorteada | Operações | Risco mediano | Acerto | Líquido (pts) | Líquido (R) | 30 min sem stop |
|---|---|---|---|---|---|---|
| principal | 52 | 198 | 34% (25% a 44%); superado em 21% | -7.9 (-69.0 a +59.6); superado em 36% | -0.05 (-0.33 a +0.25); superado em 45% | -4.5 (-57.7 a +60.0); superado em 36% |
| sem zigue-zague | 166 | 165 | 33% (26% a 38%); superado em 32% | -13.4 (-50.2 a +16.7); superado em 53% | -0.08 (-0.30 a +0.07); superado em 38% | -5.1 (-36.2 a +21.7); superado em 79% |

## WIN M15 · 2023-03-28 → 2026-02-04 (704 dias)

| Grupo | Operações | Acerto | Risco mediano | Bruto (pts) | Líquido (pts) | Líquido (R) | Fator de lucro | t (dias) | 30 min sem stop (t) |
|---|---|---|---|---|---|---|---|---|---|
| **principal** | 30 | 23% | 192 | -71.2 | -73.7 | -0.40 | 0.53 | -1.5 | -56.8 (-1.7) |
| sem zigue-zague | 115 | 29% | 180 | -35.3 | -37.8 | -0.24 | 0.74 | -1.0 | -33.3 (-1.5) |
| controle: inside bar sem contexto | 2093 | 33% | 205 | -18.4 | -20.9 | -0.10 | 0.87 | -1.0 | +1.0 (+0.4) |
| principal (otimista) | 30 | 27% | 192 | -56.0 | -58.5 | -0.30 | 0.61 | -1.2 | -56.8 (-1.7) |
| sem zigue-zague (otimista) | 114 | 35% | 180 | -4.2 | -6.7 | -0.04 | 0.95 | +0.0 | -36.5 (-1.6) |
| principal, só compra (o vídeo) | 17 | 35% | 205 | -7.4 | -9.9 | -0.09 | 0.93 | -0.1 | -70.0 (-1.5) |
| principal, só venda | 13 | 8% | 175 | -154.6 | -157.1 | -0.81 | 0.11 | -4.1 | -39.6 (-0.8) |
| principal, ano 2023 | 8 | 38% | 212 | +16.2 | +13.8 | +0.12 | 1.10 | +0.1 | -51.2 (-0.8) |
| principal, ano 2024 | 6 | 0% | 172 | -196.7 | -199.2 | -1.04 | 0.00 | -5.8 | -57.5 (-1.1) |
| principal, ano 2025 | 14 | 21% | 198 | -109.6 | -112.1 | -0.55 | 0.30 | -2.2 | -72.1 (-1.2) |
| principal, ano 2026 | 2 | 50% | 245 | +225.0 | +222.5 | +0.47 | 3.44 | +0.0 | +30.0 (+0.0) |

Pelo total de cada dia: principal: Sharpe -0.90, t -1.5; sem zigue-zague: Sharpe -0.78, t -1.3; controle: inside bar sem contexto: Sharpe -1.70, t -2.8; principal (otimista): Sharpe -0.70, t -1.2; sem zigue-zague (otimista): Sharpe -0.13, t -0.2.

Principal: total -2210.0 pts, sem os 5 melhores dias -4337.5. Saídas: stop 73%, alvo 17%, fim do dia 10%.

| Hora sorteada | Operações | Risco mediano | Acerto | Líquido (pts) | Líquido (R) | 30 min sem stop |
|---|---|---|---|---|---|---|
| principal | 30 | 192 | 33% (17% a 47%); superado em 9% | -12.5 (-85.2 a +55.0); superado em 9% | -0.09 (-0.49 a +0.23); superado em 9% | -8.5 (-84.6 a +50.4); superado em 11% |
| sem zigue-zague | 115 | 180 | 35% (28% a 43%); superado em 6% | -8.8 (-48.3 a +24.9); superado em 11% | -0.04 (-0.25 a +0.16); superado em 7% | +0.5 (-29.8 a +33.7); superado em 4% |

## WDO M10 · 2023-04-10 → 2026-02-05 (697 dias)

| Grupo | Operações | Acerto | Risco mediano | Bruto (pts) | Líquido (pts) | Líquido (R) | Fator de lucro | t (dias) | 30 min sem stop (t) |
|---|---|---|---|---|---|---|---|---|---|
| **principal** | 38 | 34% | 6 | -0.1 | -0.3 | -0.08 | 0.94 | -0.0 | -0.5 (-0.3) |
| sem zigue-zague | 118 | 29% | 6 | -1.7 | -1.9 | -0.28 | 0.64 | -1.7 | -1.3 (-1.9) |
| literal | 3 | 33% | 6 | +3.0 | +2.8 | -0.10 | 1.66 | +0.3 | -1.8 (-0.5) |
| controle: inside bar sem contexto | 2491 | 31% | 7 | -1.1 | -1.3 | -0.21 | 0.76 | -2.3 | -0.4 (-0.7) |
| principal (otimista) | 38 | 42% | 6 | +1.5 | +1.3 | +0.13 | 1.30 | +0.8 | -0.5 (-0.3) |
| sem zigue-zague (otimista) | 117 | 33% | 6 | -0.9 | -1.1 | -0.14 | 0.78 | -0.8 | -1.3 (-1.9) |
| principal, só compra (o vídeo) | 21 | 38% | 6 | +0.9 | +0.6 | +0.10 | 1.13 | +0.2 | +1.1 (+0.8) |
| principal, só venda | 17 | 29% | 6 | -1.2 | -1.4 | -0.31 | 0.71 | -0.6 | -2.4 (-1.4) |
| principal, ano 2023 | 11 | 55% | 7 | +4.7 | +4.5 | +0.41 | 2.36 | +1.2 | +0.6 (+0.6) |
| principal, ano 2024 | 13 | 23% | 6 | -1.5 | -1.7 | -0.26 | 0.70 | -0.5 | -1.0 (-0.3) |
| principal, ano 2025 | 14 | 29% | 6 | -2.5 | -2.8 | -0.31 | 0.47 | -1.0 | -0.9 (-0.5) |

Pelo total de cada dia: principal: Sharpe -0.10, t -0.2; sem zigue-zague: Sharpe -1.24, t -2.1; literal: Sharpe 0.22, t +0.4; controle: inside bar sem contexto: Sharpe -3.23, t -5.4; principal (otimista): Sharpe 0.40, t +0.7; sem zigue-zague (otimista): Sharpe -0.70, t -1.2.

Principal: total -11.6 pts, sem os 5 melhores dias -115.4. Saídas: stop 60%, alvo 29%, fim do dia 10%.

| Hora sorteada | Operações | Risco mediano | Acerto | Líquido (pts) | Líquido (R) | 30 min sem stop |
|---|---|---|---|---|---|---|
| principal | 38 | 6 | 33% (24% a 45%); superado em 52% | -1.3 (-3.5 a +1.5); superado em 78% | -0.20 (-0.51 a +0.09); superado em 71% | -0.5 (-2.9 a +1.7); superado em 49% |
| sem zigue-zague | 118 | 6 | 33% (26% a 39%); superado em 14% | -1.2 (-2.4 a +0.2); superado em 22% | -0.20 (-0.37 a -0.01); superado em 23% | -0.4 (-1.4 a +0.8); superado em 12% |

## WDO M15 · 2023-04-10 → 2026-02-05 (697 dias)

| Grupo | Operações | Acerto | Risco mediano | Bruto (pts) | Líquido (pts) | Líquido (R) | Fator de lucro | t (dias) | 30 min sem stop (t) |
|---|---|---|---|---|---|---|---|---|---|
| **principal** | 25 | 24% | 8 | -1.8 | -2.1 | -0.30 | 0.63 | -0.8 | -1.9 (-1.5) |
| sem zigue-zague | 84 | 36% | 6 | +0.9 | +0.7 | -0.09 | 1.15 | +0.8 | -0.6 (-0.6) |
| literal | 2 | 0% | 10 | -10.2 | -10.5 | -1.09 | 0.00 | +0.0 | -5.2 (+0.0) |
| controle: inside bar sem contexto | 1734 | 33% | 8 | -0.9 | -1.2 | -0.16 | 0.81 | -1.4 | -0.2 (+0.1) |
| principal (otimista) | 25 | 32% | 8 | +0.5 | +0.2 | -0.03 | 1.05 | +0.3 | -1.9 (-1.5) |
| sem zigue-zague (otimista) | 83 | 41% | 6 | +2.3 | +2.0 | +0.07 | 1.49 | +1.7 | -0.6 (-0.6) |
| principal, só compra (o vídeo) | 13 | 38% | 7 | +0.9 | +0.7 | +0.07 | 1.14 | +0.2 | -1.5 (-0.7) |
| principal, só venda | 12 | 8% | 8 | -4.8 | -5.1 | -0.69 | 0.22 | -2.0 | -2.4 (-2.0) |
| principal, ano 2023 | 8 | 25% | 8 | -1.5 | -1.7 | -0.35 | 0.69 | -0.5 | -3.6 (-1.7) |
| principal, ano 2024 | 11 | 18% | 7 | -2.9 | -3.1 | -0.46 | 0.48 | -0.8 | -0.6 (-0.2) |
| principal, ano 2025 | 6 | 33% | 8 | -0.3 | -0.6 | +0.08 | 0.89 | -0.1 | -2.2 (-1.0) |

Pelo total de cada dia: principal: Sharpe -0.59, t -1.0; sem zigue-zague: Sharpe 0.30, t +0.5; literal: Sharpe -0.79, t -1.3; controle: inside bar sem contexto: Sharpe -2.13, t -3.5; principal (otimista): Sharpe 0.06, t +0.1; sem zigue-zague (otimista): Sharpe 0.86, t +1.4.

Principal: total -52.0 pts, sem os 5 melhores dias -129.8. Saídas: stop 68%, alvo 24%, fim do dia 8%.

| Hora sorteada | Operações | Risco mediano | Acerto | Líquido (pts) | Líquido (R) | 30 min sem stop |
|---|---|---|---|---|---|---|
| principal | 25 | 8 | 30% (16% a 44%); superado em 18% | -1.8 (-4.8 a +1.2); superado em 45% | -0.25 (-0.66 a +0.11); superado em 39% | -0.9 (-3.6 a +1.6); superado em 27% |
| sem zigue-zague | 84 | 6 | 33% (25% a 41%); superado em 68% | -1.1 (-2.9 a +0.8); superado em 94% | -0.19 (-0.41 a +0.03); superado em 70% | -0.4 (-1.5 a +0.9); superado em 39% |
