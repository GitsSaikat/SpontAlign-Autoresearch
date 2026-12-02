# Documented scope

make generated and curated datasets auditable and replayable.

Start with the scientific question and the smallest useful result. Select exact definitions from [the source-use record](source-use.json). For a software operation, read its retained signature, parameters, return values and conventions before writing a call. For analysis, write the actual equations and assumptions, then test a known-answer case. Use context sources for interpretation and provenance records for attribution. Keep the result within the selected definition and the observed evidence.

Read [the bundled definition units](documented-definitions.json) for these exact locations.

## Definitions to inspect

- `datasets-0009` — src/datasets/utils/sharding.py; retained lines 2097–2360.
- `datasets-0005` — src/datasets/features/features.py; retained lines 741–1594.
- `pyarrow-0006` — docs/source/python/dataset.rst; retained lines 4078–4944.
- `pyarrow-0004` — docs/source/python/compute.rst; retained lines 2509–3065.
- `distilabel-0017` — src/distilabel/utils/template.py; retained lines 1631–1994.

Choose the operation actually defined at these locations, then use the workflow to design its scientific test.

## Context to read

- `distilabel-0011` — examples/image_generation.py.
