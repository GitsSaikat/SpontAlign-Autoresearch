# Documented scope

build and validate credit-risk models on an explicit population.

Start with the scientific question and the smallest useful result. Select exact definitions from [the source-use record](source-use.json). For a software operation, read its retained signature, parameters, return values and conventions before writing a call. For analysis, write the actual equations and assumptions, then test a known-answer case. Use context sources for interpretation and provenance records for attribution. Keep the result within the selected definition and the observed evidence.

Read [the bundled definition units](documented-definitions.json) for these exact locations.

## Definitions to inspect

- `scikit_learn:25` — doc/modules/calibration.rst; retained lines 17277–17660.
- `scikit_learn:27` — examples/calibration/plot_calibration.py; retained lines 17692–17832.
- `lightgbm:3` — docs/Parameters.rst; retained lines 263–1750.
- `lightgbm:4` — docs/Parameters-Tuning.rst; retained lines 1763–1984.
- `statsmodels:31` — examples/python/regression_diagnostics.py; retained lines 7185–7352.
- `statsmodels:32` — examples/notebooks/regression_diagnostics.ipynb; retained lines 7365–7540.

Choose the operation actually defined at these locations, then use the workflow to design its scientific test.
