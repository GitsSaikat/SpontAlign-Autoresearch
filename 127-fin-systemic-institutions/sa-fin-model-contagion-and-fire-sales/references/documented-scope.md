# Documented scope

test financial transmission mechanisms in systemic stress.

Start with the scientific question and the smallest useful result. Select exact definitions from [the source-use record](source-use.json). For a software operation, read its retained signature, parameters, return values and conventions before writing a call. For analysis, write the actual equations and assumptions, then test a known-answer case. Use context sources for interpretation and provenance records for attribution. Keep the result within the selected definition and the observed evidence.

Read [the bundled definition units](documented-definitions.json) for these exact locations.

## Definitions to inspect

- `networkx:7` — networkx/algorithms/shortest_paths/weighted.py; retained lines 781–3323.
- `networkx:12` — networkx/algorithms/centrality/katz.py; retained lines 4318–4649.
- `igraph:5` — src/igraph/community.py; retained lines 810–1447.
- `igraph:3` — README.md; retained lines 439–767.
- `ore:28` — Examples/Exposure/Input/scenario.csv; retained lines 38887–42688.
- `ore:4` — Docs/userguide.pdf; retained lines 180–17168.

Choose the operation actually defined at these locations, then use the workflow to design its scientific test.
