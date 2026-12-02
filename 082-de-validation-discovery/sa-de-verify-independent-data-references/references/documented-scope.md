# Documented scope

check scientific transformations through a small implementation with different failure modes.

Start with the scientific question and the smallest useful result. Select exact definitions from [the source-use record](source-use.json). For a software operation, read its retained signature, parameters, return values and conventions before writing a call. For analysis, write the actual equations and assumptions, then test a known-answer case. Use context sources for interpretation and provenance records for attribution. Keep the result within the selected definition and the observed evidence.

Read [the bundled definition units](documented-definitions.json) for these exact locations.

## Definitions to inspect

- `pandera-0003` — docs/source/dataframe_schemas.md; retained lines 1294–2167.
- `polars-0001` — docs/source/user-guide/concepts/data-types-and-structures.md; retained lines 21–237.
- `pandas-0005` — doc/source/user_guide/merging.rst; retained lines 10631–11742.

Choose the operation actually defined at these locations, then use the workflow to design its scientific test.
