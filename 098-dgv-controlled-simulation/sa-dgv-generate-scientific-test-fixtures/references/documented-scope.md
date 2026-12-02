# Documented scope

construct small data examples that exercise scientific edge cases.

Start with the scientific question and the smallest useful result. Select exact definitions from [the source-use record](source-use.json). For a software operation, read its retained signature, parameters, return values and conventions before writing a call. For analysis, write the actual equations and assumptions, then test a known-answer case. Use context sources for interpretation and provenance records for attribution. Keep the result within the selected definition and the observed evidence.

Read [the bundled definition units](documented-definitions.json) for these exact locations.

## Definitions to inspect

- `faker-0005` — docs/pytest-fixtures.rst; retained lines 726–1139.
- `hypothesis-0006` — hypothesis/src/hypothesis/_settings.py; retained lines 780–1241.
- `hypothesis-0009` — hypothesis/src/hypothesis/stateful.py; retained lines 1868–2062.
- `pyarrow-0005` — docs/source/python/data.rst; retained lines 3075–4068.
- `pyarrow-0006` — docs/source/python/dataset.rst; retained lines 4078–4944.

Choose the operation actually defined at these locations, then use the workflow to design its scientific test.

## Context to read

- `faker-0004` — docs/communityproviders.rst.
