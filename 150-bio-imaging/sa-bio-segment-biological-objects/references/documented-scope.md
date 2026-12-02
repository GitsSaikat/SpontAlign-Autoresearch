# Documented scope

measure cells or structures using validated segmentation.

Start with the scientific question and the smallest useful result. Select exact definitions from [the source-use record](source-use.json). For a software operation, read its retained signature, parameters, return values and conventions before writing a call. For analysis, write the actual equations and assumptions, then test a known-answer case. Use context sources for interpretation and provenance records for attribution. Keep the result within the selected definition and the observed evidence.

Read [the bundled definition units](documented-definitions.json) for these exact locations.

## Definitions to inspect

- `cellpose:3` — docs/models.rst; retained lines 24–127.
- `cellpose:4` — cellpose/models.py; retained lines 250–696.
- `scikit_image:17` — doc/examples/segmentation/plot_rag.py; retained lines 1819–1912.
- `napari:10` — docs/tutorials/annotate_segmentation.md; retained lines 3912–4399.

Choose the operation actually defined at these locations, then use the workflow to design its scientific test.

## Context to read

- `scikit_image:22` — doc/examples/segmentation/plot_regionprops.py.
