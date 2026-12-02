# Documented scope

construct dialogue and preference examples with explicit quality criteria.

Start with the scientific question and the smallest useful result. Select exact definitions from [the source-use record](source-use.json). For a software operation, read its retained signature, parameters, return values and conventions before writing a call. For analysis, write the actual equations and assumptions, then test a known-answer case. Use context sources for interpretation and provenance records for attribution. Keep the result within the selected definition and the observed evidence.

Read [the bundled definition units](documented-definitions.json) for these exact locations.

## Definitions to inspect

- `distilabel-0015` — src/distilabel/steps/tasks/quality_scorer.py; retained lines 1424–1596.
- `distilabel-0017` — src/distilabel/utils/template.py; retained lines 1631–1994.
- `transformers-0012` — src/transformers/generation/stopping_criteria.py; retained lines 2587–3150.
- `transformers-0004` — docs/source/en/chat_templating.md; retained lines 678–917.
- `argilla-0015` — docs/_source/tutorials_and_integrations/tutorials/feedback/curating-feedback-instructiondataset.ipynb; retained lines 2936–3637.
- `argilla-0011` — docs/_source/practical_guides/collect_responses.md; retained lines 1510–2007.

Choose the operation actually defined at these locations, then use the workflow to design its scientific test.
