# Documented scope

detect duplicate identities and protected-partition overlap.

Start with the scientific question and the smallest useful result. Select exact definitions from [the source-use record](source-use.json). For a software operation, read its retained signature, parameters, return values and conventions before writing a call. For analysis, write the actual equations and assumptions, then test a known-answer case. Use context sources for interpretation and provenance records for attribution. Keep the result within the selected definition and the observed evidence.

Read [the bundled definition units](documented-definitions.json) for these exact locations.

## Definitions to inspect

- `duckdb-0013` — docs/stable/sql/query_syntax/from.md; retained lines 2247–2823.
- `duckdb-0012` — docs/stable/sql/introduction.md; retained lines 1825–2237.
- `datasets-0007` — src/datasets/splits.py; retained lines 1739–2052.
- `datasets-0005` — src/datasets/features/features.py; retained lines 741–1594.
- `polars-0004` — docs/source/user-guide/concepts/expressions-and-contexts.md; retained lines 449–677.
- `polars-0003` — docs/source/user-guide/concepts/data-types-and-structures.md; retained lines 226–439.

Choose the operation actually defined at these locations, then use the workflow to design its scientific test.
