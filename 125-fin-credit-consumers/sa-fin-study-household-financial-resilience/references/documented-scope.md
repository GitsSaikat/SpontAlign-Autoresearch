# Documented scope

analyze household liquidity, debt and consumption protection.

Start with the scientific question and the smallest useful result. Select exact definitions from [the source-use record](source-use.json). For a software operation, read its retained signature, parameters, return values and conventions before writing a call. For analysis, write the actual equations and assumptions, then test a known-answer case. Use context sources for interpretation and provenance records for attribution. Keep the result within the selected definition and the observed evidence.

Read [the bundled definition units](documented-definitions.json) for these exact locations.

## Definitions to inspect

- `hark:10` — examples/Calibration/Income_calibrations.ipynb; retained lines 1888–1985.
- `hark:12` — HARK/Calibration/Income/IncomeTools.py; retained lines 2026–2803.
- `lifelines:5` — examples/Solving a mixture of exponentials and binning using interval censoring.ipynb; retained lines 189–315.
- `statsmodels:13` — examples/python/robust_models_1.py; retained lines 1842–2342.
- `statsmodels:42` — examples/incomplete/wls_extended.py; retained lines 11652–12078.

Choose the operation actually defined at these locations, then use the workflow to design its scientific test.

## Context to read

- `lifelines:4` — examples/left_censoring_experiments.py.
