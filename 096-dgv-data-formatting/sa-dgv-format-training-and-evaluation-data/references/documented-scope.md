# Documented scope

prepare task-specific text and table records with protected evaluation identities.

Start with the scientific question and the smallest useful result. Select exact definitions from [the source-use record](source-use.json). For a software operation, read its retained signature, parameters, return values and conventions before writing a call. For analysis, write the actual equations and assumptions, then test a known-answer case. Use context sources for interpretation and provenance records for attribution. Keep the result within the selected definition and the observed evidence.

Read [the bundled definition units](documented-definitions.json) for these exact locations.

## Definitions to inspect

- `transformers-0004` — docs/source/en/chat_templating.md; retained lines 678–917.
- `transformers-0006` — docs/source/en/fast_tokenizers.md; retained lines 1365–1651.
- `datasets-0005` — src/datasets/features/features.py; retained lines 741–1594.
- `datasets-0007` — src/datasets/splits.py; retained lines 1739–2052.
- `distilabel-0014` — src/distilabel/steps/formatting/dpo.py; retained lines 1190–1414.

Choose the operation actually defined at these locations, then use the workflow to design its scientific test.

## Context to read

- `distilabel-0011` — examples/image_generation.py.
