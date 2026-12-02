# Documented scope

derive text examples whose claims can be traced to source material.

Start with the scientific question and the smallest useful result. Select exact definitions from [the source-use record](source-use.json). For a software operation, read its retained signature, parameters, return values and conventions before writing a call. For analysis, write the actual equations and assumptions, then test a known-answer case. Use context sources for interpretation and provenance records for attribution. Keep the result within the selected definition and the observed evidence.

Read [the bundled definition units](documented-definitions.json) for these exact locations.

## Definitions to inspect

- `distilabel-0014` — src/distilabel/steps/formatting/dpo.py; retained lines 1190–1414.
- `distilabel-0017` — src/distilabel/utils/template.py; retained lines 1631–1994.
- `nemo_curator-0015` — tutorials/text/distributed-data-classification/multilingual-domain-classification.ipynb; retained lines 2157–2491.
- `nemo_curator-0009` — tutorials/math/2_text_preprocess.py; retained lines 1443–1599.
- `ragas-0004` — docs/concepts/metrics/available_metrics/answer_correctness.md; retained lines 587–695.
- `ragas-0015` — src/ragas/metrics/collections/answer_relevancy/util.py; retained lines 2511–2523.

Choose the operation actually defined at these locations, then use the workflow to design its scientific test.
