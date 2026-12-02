# Documented scope

identify expensive data operations without changing their scientific semantics.

Start with the scientific question and the smallest useful result. Select exact definitions from [the source-use record](source-use.json). For a software operation, read its retained signature, parameters, return values and conventions before writing a call. For analysis, write the actual equations and assumptions, then test a known-answer case. Use context sources for interpretation and provenance records for attribution. Keep the result within the selected definition and the observed evidence.

Read [the bundled definition units](documented-definitions.json) for these exact locations.

## Definitions to inspect

- `polars-0008` — docs/source/user-guide/lazy/query-plan.md; retained lines 1007–1117.
- `sqlglot-0005` — sqlglot/optimizer/optimizer.py; retained lines 1193–1236.
- `pyspark-0003` — docs/sql-performance-tuning.md; retained lines 1133–1979.

Choose the operation actually defined at these locations, then use the workflow to design its scientific test.
