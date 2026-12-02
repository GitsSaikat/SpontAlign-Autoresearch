# Documented scope

separate biological variation from batch and selection artifacts.

Start with the scientific question and the smallest useful result. Select exact definitions from [the source-use record](source-use.json). For a software operation, read its retained signature, parameters, return values and conventions before writing a call. For analysis, write the actual equations and assumptions, then test a known-answer case. Use context sources for interpretation and provenance records for attribution. Keep the result within the selected definition and the observed evidence.

Read [the bundled definition units](documented-definitions.json) for these exact locations.

## Definitions to inspect

- `pandas:21` — doc/source/user_guide/groupby.rst; retained lines 10499–12255.
- `pandas:17` — doc/source/user_guide/missing_data.rst; retained lines 7867–8630.
- `limma:6` — vignettes/pdf/usersguide.pdf; retained lines 36–8470.
- `limma:11` — man/makeContrasts.Rd; retained lines 8574–8639.
- `scvi_tools:9` — docs/user_guide/background/differential_abundance.md; retained lines 158–228.
- `scvi_tools:6` — docs/user_guide/use_case/multi_gpu_training.md; retained lines 229–317.

Choose the operation actually defined at these locations, then use the workflow to design its scientific test.
