# Documented scope

challenge transformations with generated valid and boundary inputs.

Start with the scientific question and the smallest useful result. Select exact definitions from [the source-use record](source-use.json). For a software operation, read its retained signature, parameters, return values and conventions before writing a call. For analysis, write the actual equations and assumptions, then test a known-answer case. Use context sources for interpretation and provenance records for attribution. Keep the result within the selected definition and the observed evidence.

Read [the bundled definition units](documented-definitions.json) for these exact locations.

## Definitions to inspect

- `hypothesis-0009` — hypothesis/src/hypothesis/stateful.py; retained lines 1868–2062.
- `hypothesis-0006` — hypothesis/src/hypothesis/_settings.py; retained lines 780–1241.
- `pandas-0009` — doc/source/user_guide/io.rst; retained lines 5348–12092.
- `pandas-0011` — doc/source/user_guide/missing_data.rst; retained lines 13208–13961.
- `polars-0003` — docs/source/user-guide/concepts/data-types-and-structures.md; retained lines 226–439.
- `polars-0004` — docs/source/user-guide/concepts/expressions-and-contexts.md; retained lines 449–677.

Choose the operation actually defined at these locations, then use the workflow to design its scientific test.
