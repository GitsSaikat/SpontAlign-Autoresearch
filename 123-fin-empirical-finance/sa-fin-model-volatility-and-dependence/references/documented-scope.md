# Documented scope

study financial volatility and changing asset dependence.

Start with the scientific question and the smallest useful result. Select exact definitions from [the source-use record](source-use.json). For a software operation, read its retained signature, parameters, return values and conventions before writing a call. For analysis, write the actual equations and assumptions, then test a known-answer case. Use context sources for interpretation and provenance records for attribution. Keep the result within the selected definition and the observed evidence.

Read [the bundled definition units](documented-definitions.json) for these exact locations.

## Definitions to inspect

- `arch:6` — doc/source/univariate/volatility.rst; retained lines 988–1186.
- `arch:7` — examples/univariate_volatility_modeling.ipynb; retained lines 1199–1613.
- `rugarch:5` — man/uGARCHspec-class.Rd; retained lines 185–259.
- `rmgarch:10` — man/goGARCHfit-class.Rd; retained lines 3102–3300.
- `rmgarch:11` — man/goGARCHsim-class.Rd; retained lines 3313–3418.

Choose the operation actually defined at these locations, then use the workflow to design its scientific test.

## Context to read

- `rugarch:3` — man/GARCHspec-class.Rd.
