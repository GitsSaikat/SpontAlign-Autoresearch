# Documented scope

define what generated or transformed data must mean and support.

Start with the scientific question and the smallest useful result. Select exact definitions from [the source-use record](source-use.json). For a software operation, read its retained signature, parameters, return values and conventions before writing a call. For analysis, write the actual equations and assumptions, then test a known-answer case. Use context sources for interpretation and provenance records for attribution. Keep the result within the selected definition and the observed evidence.

Read [the bundled definition units](documented-definitions.json) for these exact locations.

## Definitions to inspect

- `pandera-0004` — docs/source/dataframe_models.md; retained lines 534–1476.
- `pandera-0003` — docs/source/checks.md; retained lines 213–524.
- `pydantic-0007` — docs/concepts/models.md; retained lines 472–2323.
- `pydantic-0011` — docs/concepts/validators.md; retained lines 4133–5051.
- `sdv-0009` — sdv/sequential/par.py; retained lines 2396–2821.
- `sdv-0006` — sdv/metadata/metadata.py; retained lines 1361–2010.

Choose the operation actually defined at these locations, then use the workflow to design its scientific test.
