# Documented scope

define a dataset in terms that preserve scientific meaning across tools and runs.

Start with the scientific question and the smallest useful result. Select exact definitions from [the source-use record](source-use.json). For a software operation, read its retained signature, parameters, return values and conventions before writing a call. For analysis, write the actual equations and assumptions, then test a known-answer case. Use context sources for interpretation and provenance records for attribution. Keep the result within the selected definition and the observed evidence.

Read [the bundled definition units](documented-definitions.json) for these exact locations.

## Definitions to inspect

- `pyarrow-0002` — docs/source/python/data.rst; retained lines 587–1583.
- `pandera-0001` — docs/source/checks.md; retained lines 21–335.

Choose the operation actually defined at these locations, then use the workflow to design its scientific test.
