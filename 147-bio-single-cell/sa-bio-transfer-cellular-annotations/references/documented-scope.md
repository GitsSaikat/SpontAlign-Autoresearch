# Documented scope

evaluate cell labels and models on genuinely new biological samples.

Start with the scientific question and the smallest useful result. Select exact definitions from [the source-use record](source-use.json). For a software operation, read its retained signature, parameters, return values and conventions before writing a call. For analysis, write the actual equations and assumptions, then test a known-answer case. Use context sources for interpretation and provenance records for attribution. Keep the result within the selected definition and the observed evidence.

Read [the bundled definition units](documented-definitions.json) for these exact locations.

## Definitions to inspect

- `seurat:14` — vignettes/integration_rpca.Rmd; retained lines 1279–1474.
- `seurat:20` — vignettes/multimodal_vignette.Rmd; retained lines 1694–1946.
- `scvi_tools:10` — docs/user_guide/background/differential_expression.md; retained lines 318–549.
- `scvi_tools:12` — docs/user_guide/use_case/scvi_criticism.md; retained lines 46–90.
- `anndata:12` — src/anndata/_core/aligned_mapping.py; retained lines 8590–9267.
- `anndata:9` — docs/tutorials/concatenation.rst; retained lines 2177–2481.

Choose the operation actually defined at these locations, then use the workflow to design its scientific test.
