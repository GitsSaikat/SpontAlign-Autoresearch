# Documented scope

construct interpretable financial features without timing leakage.

Start with the scientific question and the smallest useful result. Select exact definitions from [the source-use record](source-use.json). For a software operation, read its retained signature, parameters, return values and conventions before writing a call. For analysis, write the actual equations and assumptions, then test a known-answer case. Use context sources for interpretation and provenance records for attribution. Keep the result within the selected definition and the observed evidence.

Read [the bundled definition units](documented-definitions.json) for these exact locations.

## Definitions to inspect

- `linearmodels:11` — doc/source/asset-pricing/mathematical-detail.txt; retained lines 2211–2493.
- `linearmodels:12` — examples/asset-pricing_examples.ipynb; retained lines 2506–2751.
- `performanceanalytics:3` — man/Return.read.Rd; retained lines 161–231.
- `performanceanalytics:4` — man/Return.clean.Rd; retained lines 244–302.
- `highfrequency:13` — man/getLiquidityMeasures.Rd; retained lines 5464–5703.
- `highfrequency:14` — R/liquidityMeasures.R; retained lines 5716–6139.

Choose the operation actually defined at these locations, then use the workflow to design its scientific test.
