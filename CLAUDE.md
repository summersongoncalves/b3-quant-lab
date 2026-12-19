# b3-quant-lab

Laboratório acadêmico de pesquisa quantitativa em day trade e swing trade na B3. Não é sistema de execução de ordens e não faz recomendação de investimento.

## Comandos
- `uv run pytest -q`: testes do motor (rodar depois de mexer em `backtest/` ou `research/`)
- `uv run quantlab symbols WIN`: busca símbolos no MT5 (terminal aberto e logado)
- `uv run quantlab fetch WIN$N M5 --start 2025-01-01`: baixa barras para `data/raw/`
- `uv run quantlab info|list|backtest|validate|holdout ...`: ver `src/quantlab/cli.py`
- `/ciclo SÍMBOLO TF N modo`: ciclo de agentes (`.claude/skills/ciclo/SKILL.md`)
- Front end: `uv run quantlab serve` (API somente leitura em :8000, `src/quantlab/api.py`) + `npm --prefix web run dev` (Vue em :5173, proxy de `/api`). O front lê `report.json`; se mudar o formato em `research/report.py`/`pipeline.py`, atualize `web/src/api.ts`.

`uv` foi instalado via winget. Se um shell antigo não o encontrar, use o caminho completo
`%LOCALAPPDATA%\Microsoft\WinGet\Packages\astral-sh.uv_Microsoft.Winget.Source_8wekyb3d8bbwe\uv.exe`.

## Regras invioláveis
1. **Holdout**: `store.load(..., include_holdout=True)` e `quantlab holdout` só a pedido explícito do usuário. Os agentes nunca os usam.
2. **Timing**: sinal calculado no fechamento da barra t, executado na abertura de t+1 (`backtest/engine.py`). Não mude essa convenção.
3. **Registro**: toda avaliação de pesquisa passa por `quantlab validate`, que grava em `research/registry.jsonl`. Nunca apague linhas desse arquivo: elas alimentam o Deflated Sharpe.
4. **Critérios** (`GATES` em `research/pipeline.py`) não mudam para fazer uma estratégia passar.
5. Custos em `backtest/instruments.py` são aproximados. Calibrar com nota de corretagem real.
6. **Dado novo ou campo novo: auditar ANTES de rodar qualquer estudo.** Nunca assumir que um campo significa o que o nome diz. Antes de baixar em massa ou interpretar resultado, rode e mostre ao usuário:
   - **Distribuição** de cada campo usado (ex.: lado do agressor precisa ter compra E venda em proporção plausível; bid/ask não pode ser 0).
   - **Comparação com uma fonte "verdade"** quando existir (ex.: série contínua × contrato real no mesmo dia; preço do tick × barra M1).
   - **Toda inferência ou aproximação** (ex.: "mesmo milissegundo = uma ordem", "lado pela direção do preço") tem a taxa de acerto **medida** contra a verdade antes de ser usada. Abaixo de ~90% não serve para decidir lado/evento.
   - **Sanidade do resultado**: grupos que deveriam existir não podem vir vazios (ex.: 0 eventos de venda = bug), e números bons demais são suspeitos.
   - Registre o que foi checado no relatório do estudo (seção "Auditoria dos dados").

## Fatos conhecidos dos dados (MT5 da Clear)
- **Séries contínuas (WIN$N, WDO$N)**: negócios iguais aos do contrato real, mas **todo negócio vem marcado como compra** e sem bid/ask. **Não têm lado do agressor.**
- **Contrato real (WINZ26, WDOF27…)**: lado correto, mas só desde perto do início do contrato atual. Contratos vencidos não ficam disponíveis. Histórico com lado precisa ser **gravado diariamente**.
- **Ações (BBSE3, PETR4…)**: ticks com lado desde jan/2026 (checar a cada ativo).
- Ações: negócios com flag de compra E venda juntas (1400) saem 100% dentro do spread, num preço que não estava no book (ordem oculta, direto ou RLP). Não são leilão. ~1–5% dos negócios em BBAS3/BBSE3, mas 28% em PSSA3 num trecho de 26/11. Ficam no arquivo `_p` como "inside".
- Barras de ações (D1 e M5) vêm **ajustadas por desdobramento e proventos** (BBAS3: sem salto no desdobramento de abr/2024, preço de 2021 bem abaixo do negociado na época; D1 bate 100% com o M5 agregado). Retorno já inclui dividendos; níveis antigos não são preços reais. D1 da Clear só tem ~5 anos (BBAS3 desde 20/12/2021).
- Um mesmo milissegundo pode conter compra e venda (~25% dos grupos com rajada no WIN). Agrupar sempre por milissegundo **e** lado.
- O pacote `MetaTrader5` lê `datetime` sem fuso como horário local e converte para UTC; os ticks vêm em horário do servidor. Passe `tzinfo=timezone.utc`.
- `copy_rates_from_pos` falha pedindo exatamente `maxbars` barras; use `maxbars - 1`.

## Estrutura
- `src/quantlab/data`: MT5 → Parquet com holdout congelado (`data/holdouts.json`)
- `src/quantlab/backtest`: motor vetorizado, instrumentos/custos, métricas
- `src/quantlab/research`: validação (look-ahead, walk-forward, PSR/DSR), registro, relatórios
- `src/quantlab/strategies`: uma estratégia por módulo, contrato em `__init__.py`
- `research/hypotheses`: hipóteses do estrategista; `reports/`: relatórios gerados
- `docs/`: conceitos de avaliação e funcionamento dos agentes (em português)
- Código e README em inglês; docs, hipóteses e relatórios em português.
