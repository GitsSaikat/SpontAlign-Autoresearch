# Documented scope

align assay matrices with biological samples and features.

Start with the scientific question and the smallest useful result. Select exact definitions from [the source-use record](source-use.json). For a software operation, read its retained signature, parameters, return values and conventions before writing a call. For analysis, write the actual equations and assumptions, then test a known-answer case. Use context sources for interpretation and provenance records for attribution. Keep the result within the selected definition and the observed evidence.

Read [the bundled definition units](documented-definitions.json) for these exact locations.

## Definitions to inspect

- `SummarizedExperiment:6` — man/Assays-class.Rd; retained lines 1586–1781.
- `SummarizedExperiment:7` — R/Assays-class.R; retained lines 2461–2935.
- `pandas:21` — doc/source/user_guide/groupby.rst; retained lines 10499–12255.
- `pandas:17` — doc/source/user_guide/missing_data.rst; retained lines 7867–8630.
- `anndata:24` — docs/tutorials/zarr-v3.md; retained lines 1544–1689.
- `anndata:9` — docs/tutorials/concatenation.rst; retained lines 2177–2481.

Choose the operation actually defined at these locations, then use the workflow to design its scientific test.
