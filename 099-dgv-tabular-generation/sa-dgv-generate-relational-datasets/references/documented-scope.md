# Documented scope

preserve relational structure in synthetic multi-table datasets.

Start with the scientific question and the smallest useful result. Select exact definitions from [the source-use record](source-use.json). For a software operation, read its retained signature, parameters, return values and conventions before writing a call. For analysis, write the actual equations and assumptions, then test a known-answer case. Use context sources for interpretation and provenance records for attribution. Keep the result within the selected definition and the observed evidence.

Read [the bundled definition units](documented-definitions.json) for these exact locations.

## Definitions to inspect

- `sdv-0007` — sdv/multi_table/hma.py; retained lines 2020–2306.
- `sdv-0005` — sdv/metadata/_single_table.py; retained lines 791–1351.
- `duckdb-0004` — docs/stable/clients/python/relational_api.md; retained lines 180–497.
- `duckdb-0012` — docs/stable/sql/introduction.md; retained lines 1825–2237.
- `sdmetrics-0006` — sdmetrics/reports/multi_table/base_multi_table_report.py; retained lines 570–658.
- `sdmetrics-0009` — sdmetrics/single_table/multi_column_pairs.py; retained lines 750–936.

Choose the operation actually defined at these locations, then use the workflow to design its scientific test.
