# Documented scope

study how prompts, sampling and filters shape generated text distributions.

Start with the scientific question and the smallest useful result. Select exact definitions from [the source-use record](source-use.json). For a software operation, read its retained signature, parameters, return values and conventions before writing a call. For analysis, write the actual equations and assumptions, then test a known-answer case. Use context sources for interpretation and provenance records for attribution. Keep the result within the selected definition and the observed evidence.

Read [the bundled definition units](documented-definitions.json) for these exact locations.

## Definitions to inspect

- `distilabel-0010` — docs/sections/how_to_guides/advanced/structured_generation.md; retained lines 654–881.
- `distilabel-0015` — src/distilabel/steps/tasks/quality_scorer.py; retained lines 1424–1596.
- `nemo_curator-0015` — tutorials/text/distributed-data-classification/multilingual-domain-classification.ipynb; retained lines 2157–2491.
- `nemo_curator-0009` — tutorials/math/2_text_preprocess.py; retained lines 1443–1599.
- `sentence_transformers-0004` — docs/cross_encoder/pretrained_models.md; retained lines 645–806.

Choose the operation actually defined at these locations, then use the workflow to design its scientific test.
