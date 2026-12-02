# Documented scope

generate text datasets from an explicit task and coverage specification.

Start with the scientific question and the smallest useful result. Select exact definitions from [the source-use record](source-use.json). For a software operation, read its retained signature, parameters, return values and conventions before writing a call. For analysis, write the actual equations and assumptions, then test a known-answer case. Use context sources for interpretation and provenance records for attribution. Keep the result within the selected definition and the observed evidence.

Read [the bundled definition units](documented-definitions.json) for these exact locations.

## Definitions to inspect

- `distilabel-0014` — src/distilabel/steps/formatting/dpo.py; retained lines 1190–1414.
- `distilabel-0010` — docs/sections/how_to_guides/advanced/structured_generation.md; retained lines 654–881.
- `transformers-0008` — docs/source/en/generation_strategies.md; retained lines 1752–2083.
- `transformers-0007` — docs/source/en/generation_features.md; retained lines 1661–1742.

Choose the operation actually defined at these locations, then use the workflow to design its scientific test.
