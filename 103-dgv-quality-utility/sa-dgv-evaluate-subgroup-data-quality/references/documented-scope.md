# Documented scope

test whether aggregate quality hides harmful or scientifically important subgroup errors.

Start with the scientific question and the smallest useful result. Select exact definitions from [the source-use record](source-use.json). For a software operation, read its retained signature, parameters, return values and conventions before writing a call. For analysis, write the actual equations and assumptions, then test a known-answer case. Use context sources for interpretation and provenance records for attribution. Keep the result within the selected definition and the observed evidence.

Read [the bundled definition units](documented-definitions.json) for these exact locations.

## Definitions to inspect

- `sdmetrics-0007` — sdmetrics/reports/quality_report.py; retained lines 668–672.
- `sdmetrics-0006` — sdmetrics/reports/multi_table/base_multi_table_report.py; retained lines 570–658.
- `scikit_learn-0013` — doc/modules/model_evaluation.rst; retained lines 7665–10907.
- `scikit_learn-0006` — doc/modules/calibration.rst; retained lines 1178–1536.
- `evidently-0010` — src/evidently/metrics/data_quality.py; retained lines 1883–1918.
- `evidently-0003` — examples/cookbook/descriptors.ipynb; retained lines 481–1079.

Choose the operation actually defined at these locations, then use the workflow to design its scientific test.
