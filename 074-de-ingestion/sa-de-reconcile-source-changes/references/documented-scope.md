# Documented scope

keep research datasets consistent with source updates while preserving historical reproducibility.

Start with the scientific question and the smallest useful result. Select exact definitions from [the source-use record](source-use.json). For a software operation, read its retained signature, parameters, return values and conventions before writing a call. For analysis, write the actual equations and assumptions, then test a known-answer case. Use context sources for interpretation and provenance records for attribution. Keep the result within the selected definition and the observed evidence.

Read [the bundled definition units](documented-definitions.json) for these exact locations.

## Definitions to inspect

- `dlt-0002` — docs/website/docs/general-usage/merge-loading.md; retained lines 199–1421.
- `delta_rs-0007` — docs/usage/merging-tables.md; retained lines 634–1401.
- `dbt-0002` — website/docs/docs/build/incremental-models-overview.md; retained lines 446–506.

Choose the operation actually defined at these locations, then use the workflow to design its scientific test.
