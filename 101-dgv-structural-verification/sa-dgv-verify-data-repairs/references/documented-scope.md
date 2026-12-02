# Documented scope

repair data defects without hiding changes to the scientific sample.

Start with the scientific question and the smallest useful result. Select exact definitions from [the source-use record](source-use.json). For a software operation, read its retained signature, parameters, return values and conventions before writing a call. For analysis, write the actual equations and assumptions, then test a known-answer case. Use context sources for interpretation and provenance records for attribution. Keep the result within the selected definition and the observed evidence.

Read [the bundled definition units](documented-definitions.json) for these exact locations.

## Definitions to inspect

- `pydantic-0007` — docs/concepts/models.md; retained lines 472–2323.
- `pydantic-0012` — docs/errors/validation_errors.md; retained lines 5061–7518.
- `pandera-0005` — docs/source/dataframe_schemas.md; retained lines 1486–2356.
- `pandera-0003` — docs/source/checks.md; retained lines 213–524.
- `cleanlab-0011` — docs/source/tutorials/datalab/text.ipynb; retained lines 1213–1506.
- `cleanlab-0012` — docs/source/tutorials/multiannotator.ipynb; retained lines 1515–1951.

Choose the operation actually defined at these locations, then use the workflow to design its scientific test.
