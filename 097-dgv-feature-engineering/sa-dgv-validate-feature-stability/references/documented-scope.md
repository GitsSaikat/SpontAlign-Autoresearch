# Documented scope

test whether engineered features retain their meaning under change.

Start with the scientific question and the smallest useful result. Select exact definitions from [the source-use record](source-use.json). For a software operation, read its retained signature, parameters, return values and conventions before writing a call. For analysis, write the actual equations and assumptions, then test a known-answer case. Use context sources for interpretation and provenance records for attribution. Keep the result within the selected definition and the observed evidence.

Read [the bundled definition units](documented-definitions.json) for these exact locations.

## Definitions to inspect

- `evidently-0003` — examples/cookbook/descriptors.ipynb; retained lines 481–1079.
- `evidently-0009` — src/evidently/descriptors/text_match.py; retained lines 1749–1874.
- `scikit_learn-0009` — doc/modules/cross_validation.rst; retained lines 4402–5427.
- `scikit_learn-0013` — doc/modules/model_evaluation.rst; retained lines 7665–10907.
- `polars-0003` — docs/source/user-guide/concepts/data-types-and-structures.md; retained lines 226–439.
- `polars-0004` — docs/source/user-guide/concepts/expressions-and-contexts.md; retained lines 449–677.

Choose the operation actually defined at these locations, then use the workflow to design its scientific test.
