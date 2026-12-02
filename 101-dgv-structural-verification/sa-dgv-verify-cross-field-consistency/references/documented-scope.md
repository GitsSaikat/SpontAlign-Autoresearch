# Documented scope

check that linked values and records obey declared domain relationships.

Start with the scientific question and the smallest useful result. Select exact definitions from [the source-use record](source-use.json). For a software operation, read its retained signature, parameters, return values and conventions before writing a call. For analysis, write the actual equations and assumptions, then test a known-answer case. Use context sources for interpretation and provenance records for attribution. Keep the result within the selected definition and the observed evidence.

Read [the bundled definition units](documented-definitions.json) for these exact locations.

## Definitions to inspect

- `pandera-0003` — docs/source/checks.md; retained lines 213–524.
- `pandera-0005` — docs/source/dataframe_schemas.md; retained lines 1486–2356.
- `duckdb-0012` — docs/stable/sql/introduction.md; retained lines 1825–2237.
- `duckdb-0013` — docs/stable/sql/query_syntax/from.md; retained lines 2247–2823.
- `pydantic-0007` — docs/concepts/models.md; retained lines 472–2323.
- `pydantic-0011` — docs/concepts/validators.md; retained lines 4133–5051.

Choose the operation actually defined at these locations, then use the workflow to design its scientific test.
