# Documented scope

quantify how identifying-assumption violations change conclusions.

Start with the scientific question and the smallest useful result. Select exact definitions from [the source-use record](source-use.json). For a software operation, read its retained signature, parameters, return values and conventions before writing a call. For analysis, write the actual equations and assumptions, then test a known-answer case. Use context sources for interpretation and provenance records for attribution. Keep the result within the selected definition and the observed evidence.

Read [the bundled definition units](documented-definitions.json) for these exact locations.

## Definitions to inspect

- `HonestDiD-0006` — man/createSensitivityResults_relativeMagnitudes.Rd; retained lines 326–545.
- `HonestDiD-0004` — man/createSensitivityPlot.Rd; retained lines 152–215.
- `sensemakr-0006` — man/robustness_value.Rd; retained lines 883–1047.
- `sensemakr-0008` — vignettes/sensemakr.Rmd; retained lines 1251–1607.
- `dowhy-0011` — sensitivity_analysis_testing.ipynb; retained lines 1717–1991.

Choose the operation actually defined at these locations, then use the workflow to design its scientific test.

## Context to read

- `dowhy-0005` — dowhy.causal_refuters.rst.
