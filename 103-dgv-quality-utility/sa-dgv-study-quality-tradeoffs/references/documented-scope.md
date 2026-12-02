# Documented scope

compare data-generation choices across distinct scientific objectives.

Start with the scientific question and the smallest useful result. Select exact definitions from [the source-use record](source-use.json). For a software operation, read its retained signature, parameters, return values and conventions before writing a call. For analysis, write the actual equations and assumptions, then test a known-answer case. Use context sources for interpretation and provenance records for attribution. Keep the result within the selected definition and the observed evidence.

Read [the bundled definition units](documented-definitions.json) for these exact locations.

## Definitions to inspect

- `synthcity-0006` — src/synthcity/metrics/eval_privacy.py; retained lines 874–1001.
- `synthcity-0015` — tutorials/tutorial5_differential_privacy.ipynb; retained lines 2117–2297.
- `sdmetrics-0010` — sdmetrics/timeseries/detection.py; retained lines 946–1203.
- `sdmetrics-0009` — sdmetrics/single_table/multi_column_pairs.py; retained lines 750–936.
- `anonymeter-0006` — src/anonymeter/evaluators/singling_out_evaluator.py; retained lines 732–1012.
- `anonymeter-0004` — src/anonymeter/evaluators/inference_evaluator.py; retained lines 380–545.

Choose the operation actually defined at these locations, then use the workflow to design its scientific test.
