# Documented scope

implement research transformations with explicit invariants and backend behavior.

Start with the scientific question and the smallest useful result. Select exact definitions from [the source-use record](source-use.json). For a software operation, read its retained signature, parameters, return values and conventions before writing a call. For analysis, write the actual equations and assumptions, then test a known-answer case. Use context sources for interpretation and provenance records for attribution. Keep the result within the selected definition and the observed evidence.

Read [the bundled definition units](documented-definitions.json) for these exact locations.

## Definitions to inspect

- `polars-0002` — docs/source/user-guide/concepts/expressions-and-contexts.md; retained lines 244–475.
- `pandas-0004` — doc/source/user_guide/io.rst; retained lines 3854–10624.

Choose the operation actually defined at these locations, then use the workflow to design its scientific test.
