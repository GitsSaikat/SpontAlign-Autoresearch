# Documented scope

estimate biological protein changes with explicit measurement hierarchy.

Start with the scientific question and the smallest useful result. Select exact definitions from [the source-use record](source-use.json). For a software operation, read its retained signature, parameters, return values and conventions before writing a call. For analysis, write the actual equations and assumptions, then test a known-answer case. Use context sources for interpretation and provenance records for attribution. Keep the result within the selected definition and the observed evidence.

Read [the bundled definition units](documented-definitions.json) for these exact locations.

## Definitions to inspect

- `MSstats:8` — vignettes/MSstatsWorkflow.Rmd; retained lines 1081–1692.
- `MSstats:6` — vignettes/MSstats.Rmd; retained lines 1693–2123.
- `limma:6` — vignettes/pdf/usersguide.pdf; retained lines 36–8470.
- `limma:11` — man/makeContrasts.Rd; retained lines 8574–8639.
- `pyopenms:5` — docs/source/user_guide/PSM_to_features.rst; retained lines 1198–1297.
- `pyopenms:7` — docs/source/user_guide/identification_data.rst; retained lines 1581–1815.

Choose the operation actually defined at these locations, then use the workflow to design its scientific test.
