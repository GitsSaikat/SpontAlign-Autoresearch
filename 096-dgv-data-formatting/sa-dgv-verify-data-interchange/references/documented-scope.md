# Documented scope

test whether serialization preserves the research data contract.

Start with the scientific question and the smallest useful result. Select exact definitions from [the source-use record](source-use.json). For a software operation, read its retained signature, parameters, return values and conventions before writing a call. For analysis, write the actual equations and assumptions, then test a known-answer case. Use context sources for interpretation and provenance records for attribution. Keep the result within the selected definition and the observed evidence.

Read [the bundled definition units](documented-definitions.json) for these exact locations.

## Definitions to inspect

- `pyarrow-0006` — docs/source/python/dataset.rst; retained lines 4078–4944.
- `pyarrow-0009` — docs/source/python/parquet/parquet.rst; retained lines 5974–6578.
- `pandas-0009` — doc/source/user_guide/io.rst; retained lines 5348–12092.
- `pandas-0011` — doc/source/user_guide/missing_data.rst; retained lines 13208–13961.
- `duckdb-0005` — docs/stable/data/csv/overview.md; retained lines 507–728.
- `duckdb-0007` — docs/stable/data/parquet/overview.md; retained lines 878–1191.

Choose the operation actually defined at these locations, then use the workflow to design its scientific test.
