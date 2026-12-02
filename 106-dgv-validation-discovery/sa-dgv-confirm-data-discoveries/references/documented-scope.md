# Documented scope

confirm a selected data finding under frozen generation and analysis choices.

Start with the scientific question and the smallest useful result. Select exact definitions from [the source-use record](source-use.json). For a software operation, read its retained signature, parameters, return values and conventions before writing a call. For analysis, write the actual equations and assumptions, then test a known-answer case. Use context sources for interpretation and provenance records for attribution. Keep the result within the selected definition and the observed evidence.

Read [the bundled definition units](documented-definitions.json) for these exact locations.

## Definitions to inspect

- `scikit_learn-0013` — doc/modules/model_evaluation.rst; retained lines 7665–10907.
- `scikit_learn-0007` — doc/modules/clustering.rst; retained lines 1546–3768.
- `sdmetrics-0006` — sdmetrics/reports/multi_table/base_multi_table_report.py; retained lines 570–658.
- `sdmetrics-0010` — sdmetrics/timeseries/detection.py; retained lines 946–1203.
- `ragas-0006` — docs/concepts/metrics/available_metrics/context_recall.md; retained lines 971–1111.
- `ragas-0007` — docs/concepts/metrics/available_metrics/faithfulness.md; retained lines 1120–1268.

Choose the operation actually defined at these locations, then use the workflow to design its scientific test.
