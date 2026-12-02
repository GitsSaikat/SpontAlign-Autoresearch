# Documented scope

translate statistical results into population-relevant quantities.

Start with the scientific question and the smallest useful result. Select exact definitions from [the source-use record](source-use.json). For a software operation, read its retained signature, parameters, return values and conventions before writing a call. For analysis, write the actual equations and assumptions, then test a known-answer case. Use context sources for interpretation and provenance records for attribution. Keep the result within the selected definition and the observed evidence.

Read [the bundled definition units](documented-definitions.json) for these exact locations.

## Definitions to inspect

- `marginaleffects-0009` — man/slopes.Rd; retained lines 2362–4044.
- `marginaleffects-0004` — man/comparisons.Rd; retained lines 260–1045.
- `fixest-0005` — man/feglm.Rd; retained lines 368–1115.
- `fixest-0006` — man/feols.Rd; retained lines 1125–1967.
- `brms-0005` — man/brmsformula.Rd; retained lines 964–1647.
- `brms-0008` — man/posterior_predict.brmsfit.Rd; retained lines 1872–2011.

Choose the operation actually defined at these locations, then use the workflow to design its scientific test.
