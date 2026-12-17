# Estudo de evento: defesas de preço ("fantasma") em PSSA3

Pesquisa: 185 pregões (2026-01-02 → 2026-09-28). Holdout a partir de 2026-09-29, não usado. Gerado em 2026-12-08T10:19:23.

## Como ler
- **Defesa**: em 120 s, um preço concentrou 15+ negócios do defensor (≥25% do volume), o preço ficou preso em ±2 ticks e o defensor teve ≥2× o volume do atacante. Sem corretora: é a pegada, não o nome do player.
- **Rompeu**: depois da defesa, o preço passou 3 ticks além do nível. **Segurou**: andou 3 ticks para o outro lado.
- **Movimento**: R$/ação a favor do rompimento (ou da defesa, se segurou), a partir de 1 s depois.
- **Custo de ida e volta**: 0.043 R$/ação.
- **t (dias)**: média de cada dia como uma observação. Acima de ~2 em módulo começa a ser difícil ser acaso.

Defesas por dia: **5.5**. Desfecho: rompeu 50% · segurou 47% · nada 3% · ambíguo 0%.
Defesas **fortes** (≥ R$ 1 milhão e ≥ 20 negócios no nível): **0.3 por dia**. Desfecho: rompeu 46% · segurou 38%.

## Auditoria dos dados
- Pregões sem nenhuma defesa: 22.
- Suporte 59% · resistência 41% (os dois lados precisam existir).
- Defesas com metade ou mais do volume dentro do spread (ocultas): 13%.
- Duração mediana de uma defesa: 2.3 min.
- Pregão usado até 17:50; primeiros 10 min ignorados.

## Movimento médio depois do desfecho (R$/ação)

| Grupo | n | 10 s | 1 min | 5 min | 15 min | acerto 5 min | t (dias) 5 min |
|---|---|---|---|---|---|---|---|
| rompeu (todos) | 452 | -0.001 | -0.005 | -0.003 | -0.003 | 39% | -0.5 |
| aleatório | 2.688 | -0.000 | -0.002 | -0.002 | +0.000 | 43% | -0.1 |
| rompeu. defesa forte | 23 | +0.003 | -0.006 | -0.006 | -0.036 | 48% | -0.3 |
| segurou. defesa forte | 19 | -0.000 | -0.004 | -0.015 | -0.008 | 32% | -1.1 |
| rompeu suporte → vende | 266 | -0.001 | -0.006 | -0.004 | -0.009 | 41% | -1.0 |
| rompeu resistência → compra | 186 | -0.002 | -0.003 | -0.002 | +0.005 | 38% | +0.7 |
| rompeu. defesa oculta (dentro do spread) | 45 | -0.000 | +0.004 | +0.007 | +0.013 | 47% | +0.5 |
| rompeu. defesa agressora | 407 | -0.001 | -0.006 | -0.004 | -0.005 | 39% | -0.9 |
| segurou → a favor da defesa | 421 | -0.000 | -0.002 | -0.002 | +0.001 | 42% | +0.1 |

## Estabilidade por mês (rompimentos, R$/ação)

| Mês | 1 min | 5 min |
|---|---|---|
| 2026-01 | -0.007 | +0.001 |
| 2026-02 | +0.001 | -0.004 |
| 2026-03 | +0.002 | +0.032 |
| 2026-04 | -0.009 | -0.001 |
| 2026-05 | -0.000 | -0.020 |
| 2026-06 | -0.017 | -0.038 |
| 2026-07 | -0.004 | -0.011 |
| 2026-08 | -0.007 | -0.003 |
| 2026-09 | -0.003 | -0.003 |

## Limitações
- Sem corretora: não dá para saber se é um player só (fantasma) ou vários.
- Sem o tamanho do book: "não forma fila" é aproximado pelo volume concentrado num preço.
- Preço medido pelo último negócio: parte de movimentos de 1 tick é bid-ask bounce.
- Lista de cada defesa em episodios.csv.
