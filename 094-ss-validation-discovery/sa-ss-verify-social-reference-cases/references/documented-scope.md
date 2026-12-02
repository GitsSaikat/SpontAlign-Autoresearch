# Documented scope

check numerical and logical analyses against independent small references.

Start with the scientific question and the smallest useful result. Select exact definitions from [the source-use record](source-use.json). For a software operation, read its retained signature, parameters, return values and conventions before writing a call. For analysis, write the actual equations and assumptions, then test a known-answer case. Use context sources for interpretation and provenance records for attribution. Keep the result within the selected definition and the observed evidence.

Read [the bundled definition units](documented-definitions.json) for these exact locations.

## Definitions to inspect

- `survey-0008` — man/svydesign.Rd; retained lines 1064–1287.
- `survey-0009` — man/svyglm.Rd; retained lines 1297–1539.
- `estimatr-0009` — vignettes/mathematical-notes.Rmd; retained lines 1007–1863.
- `estimatr-0007` — man/lm_lin.Rd; retained lines 671–814.
- `targets-0008` — man/tar_target.Rd; retained lines 1318–1837.
- `targets-0007` — man/tar_option_set.Rd; retained lines 729–1308.

Choose the operation actually defined at these locations, then use the workflow to design its scientific test.
