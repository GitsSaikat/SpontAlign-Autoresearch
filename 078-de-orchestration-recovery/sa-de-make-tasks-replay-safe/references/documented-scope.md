# Documented scope

ensure retries and repeated runs do not duplicate lose or silently change research records.

Start with the scientific question and the smallest useful result. Select exact definitions from [the source-use record](source-use.json). For a software operation, read its retained signature, parameters, return values and conventions before writing a call. For analysis, write the actual equations and assumptions, then test a known-answer case. Use context sources for interpretation and provenance records for attribution. Keep the result within the selected definition and the observed evidence.

Read [the bundled definition units](documented-definitions.json) for these exact locations.

## Definitions to inspect

- `airflow-0002` — airflow-core/docs/core-concepts/dags.rst; retained lines 150–1166.
- `sqlalchemy-0001` — doc/build/core/connections.rst; retained lines 21–2845.
- `dlt-0002` — docs/website/docs/general-usage/merge-loading.md; retained lines 199–1421.

Choose the operation actually defined at these locations, then use the workflow to design its scientific test.
