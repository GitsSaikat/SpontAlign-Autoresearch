# Documented scope

evaluate which feature families add reproducible information.

Start with the scientific question and the smallest useful result. Select exact definitions from [the source-use record](source-use.json). For a software operation, read its retained signature, parameters, return values and conventions before writing a call. For analysis, write the actual equations and assumptions, then test a known-answer case. Use context sources for interpretation and provenance records for attribution. Keep the result within the selected definition and the observed evidence.

Read [the bundled definition units](documented-definitions.json) for these exact locations.

## Definitions to inspect

- `scikit_learn-0007` — doc/modules/clustering.rst; retained lines 1546–3768.
- `scikit_learn-0013` — doc/modules/model_evaluation.rst; retained lines 7665–10907.
- `statsmodels-0005` — docs/source/diagnostic.rst; retained lines 548–767.

Choose the operation actually defined at these locations, then use the workflow to design its scientific test.

## Context to read

- `statsmodels-0004` — docs/source/contrasts.rst.
