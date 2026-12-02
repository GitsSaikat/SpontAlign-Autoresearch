# Documented scope

check data results against transparent independent calculations.

Start with the scientific question and the smallest useful result. Select exact definitions from [the source-use record](source-use.json). For a software operation, read its retained signature, parameters, return values and conventions before writing a call. For analysis, write the actual equations and assumptions, then test a known-answer case. Use context sources for interpretation and provenance records for attribution. Keep the result within the selected definition and the observed evidence.

Read [the bundled definition units](documented-definitions.json) for these exact locations.

## Definitions to inspect

- `scipy-0006` — doc/source/tutorial/stats/resampling.rst; retained lines 251–362.
- `duckdb-0007` — docs/stable/data/parquet/overview.md; retained lines 878–1191.
- `duckdb-0005` — docs/stable/data/csv/overview.md; retained lines 507–728.
- `polars-0003` — docs/source/user-guide/concepts/data-types-and-structures.md; retained lines 226–439.
- `polars-0008` — docs/source/user-guide/expressions/missing-data.md; retained lines 984–1172.

Choose the operation actually defined at these locations, then use the workflow to design its scientific test.

## Context to read

- `scipy-0004` — doc/source/tutorial/stats.rst.
