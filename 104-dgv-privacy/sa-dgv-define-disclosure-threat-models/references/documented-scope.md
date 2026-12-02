# Documented scope

specify what information a synthetic-data adversary could recover.

Start with the scientific question and the smallest useful result. Select exact definitions from [the source-use record](source-use.json). For a software operation, read its retained signature, parameters, return values and conventions before writing a call. For analysis, write the actual equations and assumptions, then test a known-answer case. Use context sources for interpretation and provenance records for attribution. Keep the result within the selected definition and the observed evidence.

Read [the bundled definition units](documented-definitions.json) for these exact locations.

## Definitions to inspect

- `anonymeter-0006` — src/anonymeter/evaluators/singling_out_evaluator.py; retained lines 732–1012.
- `anonymeter-0004` — src/anonymeter/evaluators/inference_evaluator.py; retained lines 380–545.
- `presidio-0003` — docs/analyzer/customizing_nlp_models.md; retained lines 345–476.
- `presidio-0002` — docs/analyzer/adding_recognizers.md; retained lines 57–335.

Choose the operation actually defined at these locations, then use the workflow to design its scientific test.
