# Documented scope

construct robust numerical and categorical features.

Start with the scientific question and the smallest useful result. Select exact definitions from [the source-use record](source-use.json). For a software operation, read its retained signature, parameters, return values and conventions before writing a call. For analysis, write the actual equations and assumptions, then test a known-answer case. Use context sources for interpretation and provenance records for attribution. Keep the result within the selected definition and the observed evidence.

Read [the bundled definition units](documented-definitions.json) for these exact locations.

## Definitions to inspect

- `scikit_learn-0014` — doc/modules/preprocessing.rst; retained lines 10917–12228.
- `scikit_learn-0009` — doc/modules/cross_validation.rst; retained lines 4402–5427.
- `pandas-0009` — doc/source/user_guide/io.rst; retained lines 5348–12092.
- `pandas-0006` — doc/source/user_guide/categorical.rst; retained lines 462–1629.
- `polars-0003` — docs/source/user-guide/concepts/data-types-and-structures.md; retained lines 226–439.
- `polars-0014` — docs/source/user-guide/transformations/joins.md; retained lines 1905–2206.

Choose the operation actually defined at these locations, then use the workflow to design its scientific test.
