# Documented scope

evaluate whether generated text covers the intended task distribution.

Start with the scientific question and the smallest useful result. Select exact definitions from [the source-use record](source-use.json). For a software operation, read its retained signature, parameters, return values and conventions before writing a call. For analysis, write the actual equations and assumptions, then test a known-answer case. Use context sources for interpretation and provenance records for attribution. Keep the result within the selected definition and the observed evidence.

Read [the bundled definition units](documented-definitions.json) for these exact locations.

## Definitions to inspect

- `sentence_transformers-0004` — docs/cross_encoder/pretrained_models.md; retained lines 645–806.
- `quanteda.textstats-0004` — man/textstat_collocations.Rd; retained lines 177–313.
- `quanteda.textstats-0006` — man/textstat_simil.Rd; retained lines 443–688.
- `spacy-0006` — website/docs/usage/linguistic-features.mdx; retained lines 490–2513.
- `spacy-0011` — website/docs/usage/training.mdx; retained lines 7616–9659.

Choose the operation actually defined at these locations, then use the workflow to design its scientific test.

## Context to read

- `sentence_transformers-0012` — examples/sparse_encoder/evaluation/sparse_mse_evaluator.py.
