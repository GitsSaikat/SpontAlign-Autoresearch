# Documented scope

test selected finance findings under frozen independent evaluation.

Start with the scientific question and the smallest useful result. Select exact definitions from [the source-use record](source-use.json). For a software operation, read its retained signature, parameters, return values and conventions before writing a call. For analysis, write the actual equations and assumptions, then test a known-answer case. Use context sources for interpretation and provenance records for attribution. Keep the result within the selected definition and the observed evidence.

Read [the bundled definition units](documented-definitions.json) for these exact locations.

## Definitions to inspect

- `skfolio:34` — src/skfolio/model_selection/_validation.py; retained lines 11824–12777.
- `skfolio:13` — docs/user_guide/factor_models.rst; retained lines 3261–6526.
- `arch:7` — examples/univariate_volatility_modeling.ipynb; retained lines 1199–1613.
- `arch:9` — arch/univariate/volatility.py; retained lines 1879–7409.
- `linearmodels:7` — linearmodels/iv/gmm.py; retained lines 874–1592.
- `linearmodels:13` — linearmodels/asset_pricing/model.py; retained lines 2764–4486.

Choose the operation actually defined at these locations, then use the workflow to design its scientific test.
