# Documented scope

test financial factor models with consistent returns and inference.

Start with the scientific question and the smallest useful result. Select exact definitions from [the source-use record](source-use.json). For a software operation, read its retained signature, parameters, return values and conventions before writing a call. For analysis, write the actual equations and assumptions, then test a known-answer case. Use context sources for interpretation and provenance records for attribution. Keep the result within the selected definition and the observed evidence.

Read [the bundled definition units](documented-definitions.json) for these exact locations.

## Definitions to inspect

- `linearmodels:11` — doc/source/asset-pricing/mathematical-detail.txt; retained lines 2211–2493.
- `linearmodels:12` — examples/asset-pricing_examples.ipynb; retained lines 2506–2751.
- `french_data_library:21` — /pages/faculty/ken.french/Data_Library/f-f_5_factors_2x3.html; retained lines 424–431.
- `french_data_library:22` — /pages/faculty/ken.french/Data_Library/f-f_factors.html; retained lines 444–451.
- `statsmodels:17` — docs/source/statespace.rst; retained lines 3166–4073.
- `statsmodels:33` — statsmodels/stats/diagnostic.py; retained lines 7553–10086.

Choose the operation actually defined at these locations, then use the workflow to design its scientific test.
