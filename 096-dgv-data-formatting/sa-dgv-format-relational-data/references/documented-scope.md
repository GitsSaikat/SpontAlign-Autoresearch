# Documented scope

preserve keys, entities and cardinality across linked datasets.

Start with the scientific question and the smallest useful result. Select exact definitions from [the source-use record](source-use.json). For a software operation, read its retained signature, parameters, return values and conventions before writing a call. For analysis, write the actual equations and assumptions, then test a known-answer case. Use context sources for interpretation and provenance records for attribution. Keep the result within the selected definition and the observed evidence.

Read [the bundled definition units](documented-definitions.json) for these exact locations.

## Definitions to inspect

- `duckdb-0012` — docs/stable/sql/introduction.md; retained lines 1825–2237.
- `pyarrow-0006` — docs/source/python/dataset.rst; retained lines 4078–4944.
- `pyarrow-0005` — docs/source/python/data.rst; retained lines 3075–4068.
- `sdv-0005` — sdv/metadata/_single_table.py; retained lines 791–1351.
- `sdv-0006` — sdv/metadata/metadata.py; retained lines 1361–2010.

Choose the operation actually defined at these locations, then use the workflow to design its scientific test.

## Context to read

- `duckdb-0010` — docs/stable/guides/sql_features/asof_join.md.
