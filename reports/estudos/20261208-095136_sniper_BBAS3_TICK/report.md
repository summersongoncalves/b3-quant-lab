# Estudo de evento: snipers em BBAS3

Pesquisa: 185 pregões (2026-01-02 → 2026-09-28). Holdout a partir de 2026-09-29, não usado. Gerado em 2026-12-08T09:51:36.

## Como ler
- **Sniper**: ordem agressora que atravessou 2+ preços no mesmo milissegundo. Rajadas do mesmo lado com menos de 10 s entre si contam uma vez só.
- **Movimento**: R$/ação que o preço andou **a favor do sniper**, medidos a partir de 1 s depois dele (o seu tempo de reação). Positivo = continuou; negativo = voltou.
- **Custo de ida e volta**: 0.031 R$/ação. Uma vantagem só existe se o movimento médio for maior que isso (seguindo o sniper) ou menor que o negativo disso (operando contra).
- **t (dias)**: estatística t usando a média de cada dia como uma observação. Acima de ~2 em módulo começa a ser difícil ser acaso.

Snipers por dia (depois de juntar rajadas): **145**. Movimento que acontece durante o seu 1 s de atraso: **-0.006 R$/ação** em média.

## Auditoria dos dados
- Eventos de compra: 49% | venda: 51% (os dois lados precisam existir).
- Pregões sem nenhum evento: 0.
- Cortes dos terços de volume: 1.900 e 9.100.
- Fim do pregão usado: 17:50.

## Movimento médio depois do sniper (R$/ação, a favor do sniper)

| Grupo | n | 10 s | 1 min | 5 min | 15 min | acerto 5 min | t (dias) 5 min |
|---|---|---|---|---|---|---|---|
| todos | 26.812 | -0.003 | -0.004 | -0.004 | -0.005 | 39% | -13.5 |
| aleatório | 80.436 | -0.000 | -0.000 | -0.000 | +0.001 | 42% | +0.1 |
| 2 níveis | 24.095 | -0.003 | -0.004 | -0.004 | -0.005 | 39% | -13.1 |
| 3 níveis | 1.936 | -0.002 | -0.004 | -0.005 | -0.006 | 42% | -3.4 |
| 4+ níveis | 781 | -0.003 | -0.006 | -0.005 | -0.004 | 41% | -1.7 |
| vol terço baixo | 8.938 | -0.004 | -0.004 | -0.005 | -0.006 | 37% | -8.9 |
| vol terço médio | 8.937 | -0.003 | -0.004 | -0.005 | -0.006 | 38% | -9.5 |
| vol terço alto | 8.937 | -0.002 | -0.003 | -0.003 | -0.003 | 42% | -5.4 |
| compra (side +1) | 13.102 | -0.003 | -0.004 | -0.005 | -0.007 | 39% | -7.2 |
| venda (side -1) | 13.710 | -0.003 | -0.004 | -0.004 | -0.003 | 39% | -6.9 |

## Estabilidade por mês (movimento médio, R$/ação)

| Mês | 1 min | 5 min |
|---|---|---|
| 2026-01 | -0.005 | -0.005 |
| 2026-02 | -0.004 | -0.004 |
| 2026-03 | -0.004 | -0.005 |
| 2026-04 | -0.004 | -0.004 |
| 2026-05 | -0.005 | -0.006 |
| 2026-06 | -0.004 | -0.005 |
| 2026-07 | -0.004 | -0.004 |
| 2026-08 | -0.003 | -0.003 |
| 2026-09 | -0.003 | -0.003 |

## Limitações
- Ordem agressora aproximada por milissegundo + lado: duas ordens no mesmo ms viram uma.
- Série contínua (WIN$N/WDO$N): na rolagem de contrato o preço salta; o efeito é pequeno em horizontes de minutos.
- Sem corretora: não dá para separar quem é o sniper (institucional, HFT, varejo em pânico).
- É um estudo descritivo. Se algo passar do custo, ainda precisa virar estratégia e passar pela validação completa.
