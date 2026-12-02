# Documented scope

express social models with explicit priors and posterior checks.

Start with the scientific question and the smallest useful result. Select exact definitions from [the source-use record](source-use.json). For a software operation, read its retained signature, parameters, return values and conventions before writing a call. For analysis, write the actual equations and assumptions, then test a known-answer case. Use context sources for interpretation and provenance records for attribution. Keep the result within the selected definition and the observed evidence.

Read [the bundled definition units](documented-definitions.json) for these exact locations.

## Definitions to inspect

- `brms-0010` — man/set_prior.Rd; retained lines 2135–2562.
- `brms-0008` — man/posterior_predict.brmsfit.Rd; retained lines 1872–2011.
- `stan-0003` — src/stan-users-guide/posterior-predictive-checks.Rmd; retained lines 467–1049.
- `stan-0004` — src/stan-users-guide/regression.Rmd; retained lines 1059–3049.

Choose the operation actually defined at these locations, then use the workflow to design its scientific test.
