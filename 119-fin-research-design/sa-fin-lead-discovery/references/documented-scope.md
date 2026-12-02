# Documented scope

investigate a financial question through a bounded scientific cycle.

Start with the scientific question and the smallest useful result. Select exact definitions from [the source-use record](source-use.json). For a software operation, read its retained signature, parameters, return values and conventions before writing a call. For analysis, write the actual equations and assumptions, then test a known-answer case. Use context sources for interpretation and provenance records for attribution. Keep the result within the selected definition and the observed evidence.

Read [the bundled definition units](documented-definitions.json) for these exact locations.

## Definitions to inspect

- `linearmodels:13` — linearmodels/asset_pricing/model.py; retained lines 2764–4486.
- `linearmodels:7` — linearmodels/iv/gmm.py; retained lines 874–1592.
- `ore:12` — Examples/XvaRisk/Input/marketdata.csv; retained lines 21764–31163.
- `ore:4` — Docs/userguide.pdf; retained lines 180–17168.
- `hark:14` — examples/LifecycleModel/EstimationParameters.py; retained lines 3084–3553.
- `hark:42` — examples/ConsPortfolioModel/RiskyAssetConsumerType.ipynb; retained lines 18953–19376.

Choose the operation actually defined at these locations, then use the workflow to design its scientific test.
