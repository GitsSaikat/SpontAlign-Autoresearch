# Documented scope

choose file partition and row-group structure using measured workload requirements.

Start with the scientific question and the smallest useful result. Select exact definitions from [the source-use record](source-use.json). For a software operation, read its retained signature, parameters, return values and conventions before writing a call. For analysis, write the actual equations and assumptions, then test a known-answer case. Use context sources for interpretation and provenance records for attribution. Keep the result within the selected definition and the observed evidence.

Read [the bundled definition units](documented-definitions.json) for these exact locations.

## Definitions to inspect

- `pyarrow-0003` — docs/source/python/dataset.rst; retained lines 1590–2460.
- `pyspark-0001` — docs/sql-data-sources-parquet.md; retained lines 21–754.

Choose the operation actually defined at these locations, then use the workflow to design its scientific test.
