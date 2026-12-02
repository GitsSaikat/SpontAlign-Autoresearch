# Documented scope

prespecify data and systems comparisons so exploratory choices do not contaminate confirmation.

Start with the scientific question and the smallest useful result. Select exact definitions from [the source-use record](source-use.json). For a software operation, read its retained signature, parameters, return values and conventions before writing a call. For analysis, write the actual equations and assumptions, then test a known-answer case. Use context sources for interpretation and provenance records for attribution. Keep the result within the selected definition and the observed evidence.

Read [the bundled definition units](documented-definitions.json) for these exact locations.

## Definitions to inspect

- `dagster-0004` — docs/docs/examples/best-practices/partition-backfill-strategies.md; retained lines 240–377.
- `pandera-0003` — docs/source/dataframe_schemas.md; retained lines 1294–2167.

Choose the operation actually defined at these locations, then use the workflow to design its scientific test.

## Context to read

- `dask-0001` — docs/source/best-practices.rst.
