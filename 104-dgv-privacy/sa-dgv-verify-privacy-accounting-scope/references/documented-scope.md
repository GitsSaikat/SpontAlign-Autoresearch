# Documented scope

audit whether a privacy claim covers the actual data workflow.

Start with the scientific question and the smallest useful result. Select exact definitions from [the source-use record](source-use.json). For a software operation, read its retained signature, parameters, return values and conventions before writing a call. For analysis, write the actual equations and assumptions, then test a known-answer case. Use context sources for interpretation and provenance records for attribution. Keep the result within the selected definition and the observed evidence.

Read [the bundled definition units](documented-definitions.json) for these exact locations.

## Definitions to inspect

- `opacus-0006` — opacus/privacy_engine.py; retained lines 700–967.
- `opacus-0010` — tutorials/guide_to_module_validator.ipynb; retained lines 1275–1616.
- `anonymeter-0007` — src/anonymeter/stats/confidence.py; retained lines 1023–1320.
- `anonymeter-0004` — src/anonymeter/evaluators/inference_evaluator.py; retained lines 380–545.

Choose the operation actually defined at these locations, then use the workflow to design its scientific test.

## Context to read

- `diffprivlib-0003` — docs/modules/accountant.rst.
- `diffprivlib-0006` — docs/modules/tools.rst.
