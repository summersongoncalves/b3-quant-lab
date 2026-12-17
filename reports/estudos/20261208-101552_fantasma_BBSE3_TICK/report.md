# Estudo de evento: defesas de preço ("fantasma") em BBSE3

Pesquisa: 185 pregões (2026-01-02 → 2026-09-28). Holdout a partir de 2026-09-29, não usado. Gerado em 2026-12-08T10:15:52.

## Como ler
- **Defesa**: em 120 s, um preço concentrou 15+ negócios do defensor (≥25% do volume), o preço ficou preso em ±2 ticks e o defensor teve ≥2× o volume do atacante. Sem corretora: é a pegada, não o nome do player.
- **Rompeu**: depois da defesa, o preço passou 3 ticks além do nível. **Segurou**: andou 3 ticks para o outro lado.
- **Movimento**: R$/ação a favor do rompimento (ou da defesa, se segurou), a partir de 1 s depois.
- **Custo de ida e volta**: 0.037 R$/ação.
- **t (dias)**: média de cada dia como uma observação. Acima de ~2 em módulo começa a ser difícil ser acaso.

Defesas por dia: **69.2**. Desfecho: rompeu 45% · segurou 46% · nada 10% · ambíguo 0%.
Defesas **fortes** (≥ R$ 1 milhão e ≥ 20 negócios no nível): **2.5 por dia**. Desfecho: rompeu 49% · segurou 44%.

## Auditoria dos dados
- Pregões sem nenhuma defesa: 0.
- Suporte 56% · resistência 44% (os dois lados precisam existir).
- Defesas com metade ou mais do volume dentro do spread (ocultas): 2%.
- Duração mediana de uma defesa: 2.5 min.
- Pregão usado até 17:50; primeiros 10 min ignorados.

## Movimento médio depois do desfecho (R$/ação)

| Grupo | n | 10 s | 1 min | 5 min | 15 min | acerto 5 min | t (dias) 5 min |
|---|---|---|---|---|---|---|---|
| rompeu (todos) | 4.540 | -0.002 | -0.003 | -0.003 | -0.003 | 38% | -4.1 |
| aleatório | 27.861 | +0.000 | -0.000 | +0.000 | +0.001 | 42% | +1.1 |
| rompeu. defesa forte | 185 | -0.001 | -0.002 | -0.002 | -0.008 | 38% | +0.3 |
| segurou. defesa forte | 176 | -0.001 | -0.004 | -0.005 | +0.007 | 36% | -0.7 |
| rompeu suporte → vende | 2.556 | -0.003 | -0.004 | -0.003 | -0.002 | 37% | -1.7 |
| rompeu resistência → compra | 1.984 | -0.002 | -0.003 | -0.003 | -0.005 | 39% | -0.6 |
| rompeu. defesa oculta (dentro do spread) | 86 | -0.002 | -0.005 | +0.000 | -0.002 | 38% | +0.2 |
| rompeu. defesa agressora | 4.454 | -0.002 | -0.003 | -0.003 | -0.003 | 38% | -4.2 |
| segurou → a favor da defesa | 4.747 | -0.001 | -0.002 | -0.003 | -0.002 | 39% | -4.9 |

## Estabilidade por mês (rompimentos, R$/ação)

| Mês | 1 min | 5 min |
|---|---|---|
| 2026-01 | -0.002 | +0.001 |
| 2026-02 | -0.005 | -0.004 |
| 2026-03 | -0.002 | -0.002 |
| 2026-04 | -0.004 | -0.007 |
| 2026-05 | -0.005 | -0.010 |
| 2026-06 | -0.004 | -0.003 |
| 2026-07 | -0.004 | -0.002 |
| 2026-08 | -0.003 | -0.002 |
| 2026-09 | -0.003 | +0.001 |

## Limitações
- Sem corretora: não dá para saber se é um player só (fantasma) ou vários.
- Sem o tamanho do book: "não forma fila" é aproximado pelo volume concentrado num preço.
- Preço medido pelo último negócio: parte de movimentos de 1 tick é bid-ask bounce.
- Lista de cada defesa em episodios.csv.
