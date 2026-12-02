# Documented scope

derive testable hypotheses about how data generation changes scientific conclusions.

Start with the scientific question and the smallest useful result. Select exact definitions from [the source-use record](source-use.json). For a software operation, read its retained signature, parameters, return values and conventions before writing a call. For analysis, write the actual equations and assumptions, then test a known-answer case. Use context sources for interpretation and provenance records for attribution. Keep the result within the selected definition and the observed evidence.

Read [the bundled definition units](documented-definitions.json) for these exact locations.

## Definitions to inspect

- `simstudy-0010` — vignettes/simstudy.Rmd; retained lines 607–1125.
- `simstudy-0006` — man/genCorGen.Rd; retained lines 315–406.
- `copulas-0004` — copulas/multivariate/vine.py; retained lines 474–632.
- `copulas-0005` — copulas/univariate/base.py; retained lines 642–1173.
- `statsmodels-0005` — docs/source/diagnostic.rst; retained lines 548–767.
- `statsmodels-0012` — examples/python/robust_models_0.py; retained lines 2352–2503.

Choose the operation actually defined at these locations, then use the workflow to design its scientific test.
