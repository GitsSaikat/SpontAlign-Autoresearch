# Documented scope

define reproducible cellular states with uncertainty.

Start with the scientific question and the smallest useful result. Select exact definitions from [the source-use record](source-use.json). For a software operation, read its retained signature, parameters, return values and conventions before writing a call. For analysis, write the actual equations and assumptions, then test a known-answer case. Use context sources for interpretation and provenance records for attribution. Keep the result within the selected definition and the observed evidence.

Read [the bundled definition units](documented-definitions.json) for these exact locations.

## Definitions to inspect

- `scanpy:14` — src/scanpy/tools/_marker_gene_overlap.py; retained lines 510–820.
- `scanpy:11` — src/scanpy/neighbors/_bbknn.py; retained lines 2625–3023.
- `seurat:19` — man/FindMultiModalNeighbors.Rd; retained lines 761–849.
- `seurat:20` — vignettes/multimodal_vignette.Rmd; retained lines 1694–1946.
- `scran:6` — man/findMarkers.Rd; retained lines 237–409.
- `scran:7` — man/scoreMarkers.Rd; retained lines 410–633.

Choose the operation actually defined at these locations, then use the workflow to design its scientific test.
