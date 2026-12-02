# Documented scope

separate technical sampling from cellular and donor variation.

Start with the scientific question and the smallest useful result. Select exact definitions from [the source-use record](source-use.json). For a software operation, read its retained signature, parameters, return values and conventions before writing a call. For analysis, write the actual equations and assumptions, then test a known-answer case. Use context sources for interpretation and provenance records for attribution. Keep the result within the selected definition and the observed evidence.

Read [the bundled definition units](documented-definitions.json) for these exact locations.

## Definitions to inspect

- `scanpy:5` — src/scanpy/experimental/pp/_normalization.py; retained lines 1920–2269.
- `scanpy:4` — src/scanpy/preprocessing/_normalization.py; retained lines 3453–3970.
- `scran:7` — man/scoreMarkers.Rd; retained lines 410–633.
- `scvi_tools:5` — src/scvi/external/scviva/_log_likelihood.py; retained lines 847–965.
- `scvi_tools:4` — src/scvi/model/base/_log_likelihood.py; retained lines 990–1135.

Choose the operation actually defined at these locations, then use the workflow to design its scientific test.

## Context to read

- `scran:5` — R/utils_variance.R.
