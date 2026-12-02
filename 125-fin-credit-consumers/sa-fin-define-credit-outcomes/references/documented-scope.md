# Documented scope

specify credit-risk and consumer-outcome targets.

Start with the scientific question and the smallest useful result. Select exact definitions from [the source-use record](source-use.json). For a software operation, read its retained signature, parameters, return values and conventions before writing a call. For analysis, write the actual equations and assumptions, then test a known-answer case. Use context sources for interpretation and provenance records for attribution. Keep the result within the selected definition and the observed evidence.

Read [the bundled definition units](documented-definitions.json) for these exact locations.

## Definitions to inspect

- `lifelines:19` — lifelines/fitters/cox_time_varying_fitter.py; retained lines 5330–6199.
- `scikit_survival:7` — sksurv/svm/survival_svm.py; retained lines 2581–3866.
- `scikit_survival:6` — doc/user_guide/evaluating-survival-models.ipynb; retained lines 1805–2568.
- `edgartools:20` — edgar/financials.py; retained lines 9743–11182.

Choose the operation actually defined at these locations, then use the workflow to design its scientific test.

## Context to read

- `lifelines:18` — docs/Time varying survival regression.rst.
