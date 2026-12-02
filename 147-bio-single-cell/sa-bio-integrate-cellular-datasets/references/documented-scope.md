# Documented scope

align cellular datasets while preserving the target biological variation.

Start with the scientific question and the smallest useful result. Select exact definitions from [the source-use record](source-use.json). For a software operation, read its retained signature, parameters, return values and conventions before writing a call. For analysis, write the actual equations and assumptions, then test a known-answer case. Use context sources for interpretation and provenance records for attribution. Keep the result within the selected definition and the observed evidence.

Read [the bundled definition units](documented-definitions.json) for these exact locations.

## Definitions to inspect

- `seurat:14` — vignettes/integration_rpca.Rmd; retained lines 1279–1474.
- `seurat:20` — vignettes/multimodal_vignette.Rmd; retained lines 1694–1946.
- `scvi_tools:9` — docs/user_guide/background/differential_abundance.md; retained lines 158–228.
- `scvi_tools:6` — docs/user_guide/use_case/multi_gpu_training.md; retained lines 229–317.
- `scanpy:13` — src/scanpy/tools/_embedding_density.py; retained lines 821–1086.
- `scanpy:11` — src/scanpy/neighbors/_bbknn.py; retained lines 2625–3023.

Choose the operation actually defined at these locations, then use the workflow to design its scientific test.
