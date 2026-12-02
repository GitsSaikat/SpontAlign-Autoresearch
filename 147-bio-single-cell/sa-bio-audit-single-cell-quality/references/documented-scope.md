# Documented scope

evaluate cell-level quality without erasing biological states.

Start with the scientific question and the smallest useful result. Select exact definitions from [the source-use record](source-use.json). For a software operation, read its retained signature, parameters, return values and conventions before writing a call. For analysis, write the actual equations and assumptions, then test a known-answer case. Use context sources for interpretation and provenance records for attribution. Keep the result within the selected definition and the observed evidence.

Read [the bundled definition units](documented-definitions.json) for these exact locations.

## Definitions to inspect

- `scanpy:15` — src/scanpy/preprocessing/_simple.py; retained lines 4886–6028.
- `scanpy:7` — src/scanpy/experimental/pp/_highly_variable_genes.py; retained lines 3024–3452.
- `scater:4` — vignettes/overview.Rmd; retained lines 32–320.
- `scater:5` — man/plotXY.Rd; retained lines 390–507.
- `anndata:24` — docs/tutorials/zarr-v3.md; retained lines 1544–1689.

Choose the operation actually defined at these locations, then use the workflow to design its scientific test.

## Context to read

- `anndata:16` — docs/tutorials/index.md.
