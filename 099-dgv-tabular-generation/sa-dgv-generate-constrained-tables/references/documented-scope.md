# Documented scope

produce synthetic tables with explicit scientific constraints.

Start with the scientific question and the smallest useful result. Select exact definitions from [the source-use record](source-use.json). For a software operation, read its retained signature, parameters, return values and conventions before writing a call. For analysis, write the actual equations and assumptions, then test a known-answer case. Use context sources for interpretation and provenance records for attribution. Keep the result within the selected definition and the observed evidence.

Read [the bundled definition units](documented-definitions.json) for these exact locations.

## Definitions to inspect

- `sdv-0009` — sdv/sequential/par.py; retained lines 2396–2821.
- `sdv-0004` — sdv/cag/programmable_constraint.py; retained lines 625–781.
- `rdt-0004` — rdt/hyper_transformer.py; retained lines 609–901.
- `rdt-0005` — rdt/transformers/categorical.py; retained lines 911–1142.
- `pandera-0010` — docs/source/polars.md; retained lines 3184–4145.
- `pandera-0003` — docs/source/checks.md; retained lines 213–524.

Choose the operation actually defined at these locations, then use the workflow to design its scientific test.
