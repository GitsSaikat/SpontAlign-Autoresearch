# Documented scope

construct panels with transparent cohort and timing semantics.

Start with the scientific question and the smallest useful result. Select exact definitions from [the source-use record](source-use.json). For a software operation, read its retained signature, parameters, return values and conventions before writing a call. For analysis, write the actual equations and assumptions, then test a known-answer case. Use context sources for interpretation and provenance records for attribution. Keep the result within the selected definition and the observed evidence.

Read [the bundled definition units](documented-definitions.json) for these exact locations.

## Definitions to inspect

- `plm-0007` — man/pcdtest.Rd; retained lines 552–728.
- `plm-0008` — man/pdata.frame.Rd; retained lines 734–925.
- `tsibble-0004` — man/has_gaps.Rd; retained lines 316–368.
- `eurostat-0007` — man/eurotime2num.Rd; retained lines 563–611.
- `eurostat-0008` — man/get_eurostat.Rd; retained lines 617–1029.

Choose the operation actually defined at these locations, then use the workflow to design its scientific test.

## Context to read

- `tsibble-0008` — vignettes/intro-tsibble.Rmd.
