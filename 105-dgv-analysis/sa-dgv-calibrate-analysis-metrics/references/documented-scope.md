# Documented scope

verify that evaluation scores measure the intended research target.

Start with the scientific question and the smallest useful result. Select exact definitions from [the source-use record](source-use.json). For a software operation, read its retained signature, parameters, return values and conventions before writing a call. For analysis, write the actual equations and assumptions, then test a known-answer case. Use context sources for interpretation and provenance records for attribution. Keep the result within the selected definition and the observed evidence.

Read [the bundled definition units](documented-definitions.json) for these exact locations.

## Definitions to inspect

- `evaluate-0003` — src/evaluate/evaluator/base.py; retained lines 331–519.
- `evaluate-0004` — src/evaluate/loading.py; retained lines 528–854.
- `ragas-0007` — docs/concepts/metrics/available_metrics/faithfulness.md; retained lines 1120–1268.
- `ragas-0005` — docs/concepts/metrics/available_metrics/context_precision.md; retained lines 705–961.
- `scipy-0006` — doc/source/tutorial/stats/resampling.rst; retained lines 251–362.

Choose the operation actually defined at these locations, then use the workflow to design its scientific test.

## Context to read

- `scipy-0003` — doc/source/reference/stats.sampling.rst.
