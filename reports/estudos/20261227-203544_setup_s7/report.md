# Setup S7: inside bar no recuo da tendência

Gerado em 2026-12-27T20:35:44. Holdout não usado. Regras e critério em `setup_s7.py`, fixados antes de rodar.

**Veredito:** WIN reprovado, WDO reprovado.

## WIN M5 · 2023-03-28 → 2026-02-04 (704 dias)

| Grupo | Operações | Acerto | Risco mediano | Bruto (pts) | Líquido (pts) | Líquido (R) | Fator de lucro | t (dias) | 30 min sem stop (t) |
|---|---|---|---|---|---|---|---|---|---|
| **principal** | 102 | 28% | 115 | -24.7 | -27.2 | -0.20 | 0.74 | -1.1 | +26.7 (+1.0) |
| sem zigue-zague | 318 | 27% | 110 | -29.4 | -31.9 | -0.27 | 0.68 | -3.3 | -3.2 (-0.7) |
| literal | 6 | 33% | 112 | -38.3 | -40.8 | -0.05 | 0.57 | -0.6 | +80.8 (+0.5) |
| controle: inside bar sem contexto | 5512 | 31% | 125 | -13.2 | -15.7 | -0.13 | 0.85 | -2.3 | -3.3 (+0.3) |
| principal (otimista) | 101 | 34% | 115 | -9.2 | -11.7 | -0.04 | 0.88 | -0.4 | +26.0 (+1.0) |
| sem zigue-zague (otimista) | 316 | 31% | 110 | -16.3 | -18.8 | -0.14 | 0.80 | -2.0 | -3.9 (-0.7) |
| principal, só compra (o vídeo) | 58 | 22% | 118 | -59.2 | -61.7 | -0.38 | 0.48 | -2.4 | -8.1 (-0.3) |
| principal, só venda | 44 | 36% | 110 | +20.8 | +18.3 | +0.03 | 1.21 | +0.5 | +72.5 (+1.7) |
| principal, ano 2023 | 23 | 17% | 115 | -59.3 | -61.8 | -0.54 | 0.46 | -1.2 | -10.7 (-0.3) |
| principal, ano 2024 | 42 | 24% | 110 | -34.5 | -37.0 | -0.35 | 0.62 | -1.5 | +36.3 (+0.8) |
| principal, ano 2025 | 30 | 40% | 122 | +23.2 | +20.7 | +0.15 | 1.21 | +0.6 | +59.0 (+1.3) |
| principal, ano 2026 | 7 | 43% | 175 | -57.1 | -59.6 | +0.25 | 0.60 | -0.6 | -47.1 (-0.4) |

Pelo total de cada dia: principal: Sharpe -0.78, t -1.3; sem zigue-zague: Sharpe -1.82, t -3.0; literal: Sharpe -0.39, t -0.7; controle: inside bar sem contexto: Sharpe -2.73, t -4.6; principal (otimista): Sharpe -0.33, t -0.5; sem zigue-zague (otimista): Sharpe -1.06, t -1.8.

Principal: total -2775.0 pts, sem os 5 melhores dias -5352.5. Saídas: stop 71%, alvo 28%, fim do dia 2%.

| Hora sorteada | Operações | Risco mediano | Acerto | Líquido (pts) | Líquido (R) | 30 min sem stop |
|---|---|---|---|---|---|---|
| principal | 102 | 115 | 32% (25% a 39%); superado em 22% | -10.0 (-46.4 a +23.3); superado em 23% | -0.10 (-0.33 a +0.11); superado em 27% | -2.5 (-49.0 a +40.4); superado em 89% |
| sem zigue-zague | 318 | 110 | 31% (27% a 36%); superado em 3% | -13.4 (-30.4 a +8.6); superado em 2% | -0.13 (-0.26 a +0.04); superado em 5% | -4.7 (-27.7 a +21.2); superado em 53% |

## WIN M1 · 2026-02-10 → 2026-09-03 (136 dias)

| Grupo | Operações | Acerto | Risco mediano | Bruto (pts) | Líquido (pts) | Líquido (R) | Fator de lucro | t (dias) | 30 min sem stop (t) |
|---|---|---|---|---|---|---|---|---|---|
| **principal** | 85 | 29% | 115 | -15.2 | -17.7 | -0.21 | 0.81 | -0.3 | +15.2 (+0.5) |
| sem zigue-zague | 282 | 30% | 100 | -15.3 | -17.8 | -0.20 | 0.79 | +0.0 | +14.4 (+0.9) |
| literal | 5 | 20% | 120 | -42.0 | -44.5 | -0.49 | 0.57 | -0.5 | +38.0 (+0.2) |
| controle: inside bar sem contexto | 5509 | 31% | 100 | -15.0 | -17.5 | -0.17 | 0.80 | -6.4 | -14.4 (-2.0) |
| principal, só compra (o vídeo) | 43 | 35% | 110 | +4.1 | +1.6 | -0.04 | 1.02 | -0.0 | +40.6 (+0.4) |
| principal, só venda | 42 | 24% | 115 | -35.0 | -37.5 | -0.38 | 0.64 | -0.9 | -10.8 (+0.1) |

Pelo total de cada dia: principal: Sharpe -1.25, t -0.9; sem zigue-zague: Sharpe -2.12, t -1.6; literal: Sharpe -0.76, t -0.6; controle: inside bar sem contexto: Sharpe -9.20, t -6.8.

Principal: total -1507.5 pts, sem os 5 melhores dias -3495.0. Saídas: stop 71%, alvo 29%.

| Hora sorteada | Operações | Risco mediano | Acerto | Líquido (pts) | Líquido (R) | 30 min sem stop |
|---|---|---|---|---|---|---|
| principal | 85 | 115 | 33% (25% a 41%); superado em 16% | -11.9 (-48.3 a +14.1); superado em 37% | -0.11 (-0.39 a +0.12); superado em 24% | -3.3 (-90.0 a +76.2); superado em 63% |
| sem zigue-zague | 282 | 100 | 32% (28% a 36%); superado em 14% | -14.0 (-28.5 a +3.7); superado em 33% | -0.14 (-0.28 a -0.01); superado em 19% | -7.1 (-44.5 a +27.3); superado em 80% |

## WDO M5 · 2023-04-10 → 2026-02-05 (697 dias)

| Grupo | Operações | Acerto | Risco mediano | Bruto (pts) | Líquido (pts) | Líquido (R) | Fator de lucro | t (dias) | 30 min sem stop (t) |
|---|---|---|---|---|---|---|---|---|---|
| **principal** | 72 | 18% | 5 | -2.8 | -3.0 | -0.61 | 0.41 | -3.1 | -1.3 (-0.8) |
| sem zigue-zague | 233 | 19% | 5 | -2.4 | -2.6 | -0.57 | 0.43 | -4.7 | -1.3 (-2.3) |
| controle: inside bar sem contexto | 4367 | 27% | 5 | -1.5 | -1.7 | -0.33 | 0.64 | -10.0 | -1.0 (-6.7) |
| principal (otimista) | 72 | 22% | 5 | -2.3 | -2.5 | -0.47 | 0.49 | -2.6 | -1.3 (-0.8) |
| sem zigue-zague (otimista) | 232 | 22% | 5 | -2.0 | -2.3 | -0.48 | 0.49 | -4.1 | -1.3 (-2.4) |
| principal, só compra (o vídeo) | 42 | 19% | 6 | -2.7 | -2.9 | -0.57 | 0.46 | -2.0 | -1.8 (-1.0) |
| principal, só venda | 30 | 17% | 4 | -3.0 | -3.2 | -0.66 | 0.33 | -2.8 | -0.5 (-0.5) |
| principal, ano 2023 | 15 | 20% | 5 | -3.1 | -3.4 | -0.58 | 0.33 | -2.1 | -0.8 (-0.5) |
| principal, ano 2024 | 26 | 19% | 5 | -1.5 | -1.8 | -0.58 | 0.61 | -0.8 | -1.7 (-0.4) |
| principal, ano 2025 | 27 | 15% | 6 | -3.7 | -4.0 | -0.68 | 0.30 | -2.5 | -1.6 (-0.9) |
| principal, ano 2026 | 4 | 25% | 5 | -3.4 | -3.6 | -0.37 | 0.28 | -1.1 | +2.1 (+0.6) |

Pelo total de cada dia: principal: Sharpe -1.89, t -3.1; sem zigue-zague: Sharpe -3.00, t -5.0; controle: inside bar sem contexto: Sharpe -7.69, t -12.8; principal (otimista): Sharpe -1.58, t -2.6; sem zigue-zague (otimista): Sharpe -2.61, t -4.3.

Principal: total -218.8 pts, sem os 5 melhores dias -301.6. Saídas: stop 82%, alvo 15%, fim do dia 3%.

| Hora sorteada | Operações | Risco mediano | Acerto | Líquido (pts) | Líquido (R) | 30 min sem stop |
|---|---|---|---|---|---|---|
| principal | 72 | 5 | 30% (22% a 39%); superado em 0% | -1.2 (-2.6 a +0.2); superado em 0% | -0.25 (-0.47 a -0.01); superado em 0% | -0.5 (-2.0 a +1.1); superado em 21% |
| sem zigue-zague | 233 | 5 | 29% (24% a 35%); superado em 0% | -1.3 (-2.1 a -0.4); superado em 0% | -0.28 (-0.45 a -0.12); superado em 0% | -0.5 (-1.2 a +0.2); superado em 4% |

## WDO M1 · 2026-02-13 → 2026-09-04 (121 dias)

| Grupo | Operações | Acerto | Risco mediano | Bruto (pts) | Líquido (pts) | Líquido (R) | Fator de lucro | t (dias) | 30 min sem stop (t) |
|---|---|---|---|---|---|---|---|---|---|
| **principal** | 31 | 19% | 3 | -1.7 | -2.0 | -0.64 | 0.39 | -2.7 | -3.3 (-2.4) |
| sem zigue-zague | 91 | 18% | 3 | -1.9 | -2.2 | -0.69 | 0.34 | -5.3 | -1.2 (-1.1) |
| controle: inside bar sem contexto | 2150 | 24% | 3 | -1.3 | -1.6 | -0.48 | 0.51 | -13.2 | -0.7 (-4.1) |
| principal, só compra (o vídeo) | 14 | 7% | 4 | -3.2 | -3.5 | -1.01 | 0.11 | -4.3 | -1.0 (-0.5) |
| principal, só venda | 17 | 29% | 3 | -0.5 | -0.8 | -0.33 | 0.71 | -0.5 | -5.2 (-2.2) |

Pelo total de cada dia: principal: Sharpe -3.51, t -2.4; sem zigue-zague: Sharpe -6.04, t -4.2; controle: inside bar sem contexto: Sharpe -16.60, t -11.5.

Principal: total -61.4 pts, sem os 5 melhores dias -91.5. Saídas: stop 81%, alvo 19%.

| Hora sorteada | Operações | Risco mediano | Acerto | Líquido (pts) | Líquido (R) | 30 min sem stop |
|---|---|---|---|---|---|---|
| principal | 31 | 3 | 27% (16% a 39%); superado em 15% | -1.2 (-2.7 a +0.1); superado em 25% | -0.41 (-0.76 a -0.03); superado em 24% | -0.4 (-2.3 a +2.0); superado em 3% |
| sem zigue-zague | 91 | 3 | 27% (21% a 34%); superado em 1% | -1.2 (-1.9 a -0.5); superado em 4% | -0.41 (-0.60 a -0.21); superado em 5% | -0.4 (-1.9 a +1.0); superado em 12% |
