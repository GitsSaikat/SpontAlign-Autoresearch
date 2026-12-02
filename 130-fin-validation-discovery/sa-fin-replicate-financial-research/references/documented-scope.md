# Documented scope

reproduce finance findings and explain data or implementation discrepancies.

Start with the scientific question and the smallest useful result. Select exact definitions from [the source-use record](source-use.json). For a software operation, read its retained signature, parameters, return values and conventions before writing a call. For analysis, write the actual equations and assumptions, then test a known-answer case. Use context sources for interpretation and provenance records for attribution. Keep the result within the selected definition and the observed evidence.

Read [the bundled definition units](documented-definitions.json) for these exact locations.

## Definitions to inspect

- `linearmodels:23` — linearmodels/iv/covariance.py; retained lines 8679–9683.
- `linearmodels:24` — linearmodels/panel/covariance.py; retained lines 9696–10885.
- `statsmodels:17` — docs/source/statespace.rst; retained lines 3166–4073.
- `statsmodels:33` — statsmodels/stats/diagnostic.py; retained lines 7553–10086.
- `skfolio:8` — docs/user_guide/covariance.rst; retained lines 2114–2174.
- `skfolio:11` — examples/online_learning/plot_1_online_covariance_forecast_evaluation.py; retained lines 2231–2470.

Choose the operation actually defined at these locations, then use the workflow to design its scientific test.
