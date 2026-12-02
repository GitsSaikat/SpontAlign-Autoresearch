# Documented scope

test whether synthetic data supports a specified real-data task.

Start with the scientific question and the smallest useful result. Select exact definitions from [the source-use record](source-use.json). For a software operation, read its retained signature, parameters, return values and conventions before writing a call. For analysis, write the actual equations and assumptions, then test a known-answer case. Use context sources for interpretation and provenance records for attribution. Keep the result within the selected definition and the observed evidence.

Read [the bundled definition units](documented-definitions.json) for these exact locations.

## Definitions to inspect

- `scikit_learn-0013` — doc/modules/model_evaluation.rst; retained lines 7665–10907.
- `scikit_learn-0006` — doc/modules/calibration.rst; retained lines 1178–1536.
- `sdmetrics-0010` — sdmetrics/timeseries/detection.py; retained lines 946–1203.
- `sdmetrics-0004` — sdmetrics/demos.py; retained lines 456–543.
- `synthcity-0015` — tutorials/tutorial5_differential_privacy.ipynb; retained lines 2117–2297.
- `synthcity-0006` — src/synthcity/metrics/eval_privacy.py; retained lines 874–1001.

Choose the operation actually defined at these locations, then use the workflow to design its scientific test.
