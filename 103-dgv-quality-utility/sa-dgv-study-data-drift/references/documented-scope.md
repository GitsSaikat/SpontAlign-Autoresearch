# Documented scope

detect and explain changes between data populations or releases.

Start with the scientific question and the smallest useful result. Select exact definitions from [the source-use record](source-use.json). For a software operation, read its retained signature, parameters, return values and conventions before writing a call. For analysis, write the actual equations and assumptions, then test a known-answer case. Use context sources for interpretation and provenance records for attribution. Keep the result within the selected definition and the observed evidence.

Read [the bundled definition units](documented-definitions.json) for these exact locations.

## Definitions to inspect

- `evidently-0010` — src/evidently/metrics/data_quality.py; retained lines 1883–1918.
- `evidently-0011` — src/evidently/metrics/regression.py; retained lines 1929–2008.
- `scipy-0006` — doc/source/tutorial/stats/resampling.rst; retained lines 251–362.
- `scikit_learn-0013` — doc/modules/model_evaluation.rst; retained lines 7665–10907.
- `scikit_learn-0006` — doc/modules/calibration.rst; retained lines 1178–1536.

Choose the operation actually defined at these locations, then use the workflow to design its scientific test.

## Context to read

- `scipy-0003` — doc/source/reference/stats.sampling.rst.
