# Documented scope

estimate returns, covariance and tail inputs with honest uncertainty.

Start with the scientific question and the smallest useful result. Select exact definitions from [the source-use record](source-use.json). For a software operation, read its retained signature, parameters, return values and conventions before writing a call. For analysis, write the actual equations and assumptions, then test a known-answer case. Use context sources for interpretation and provenance records for attribution. Keep the result within the selected definition and the observed evidence.

Read [the bundled definition units](documented-definitions.json) for these exact locations.

## Definitions to inspect

- `pyportfolioopt:6` — pypfopt/expected_returns.py; retained lines 761–1076.
- `pyportfolioopt:5` — docs/ExpectedReturns.rst; retained lines 691–748.
- `riskfolio_lib:13` — riskfolio/src/Portfolio.py; retained lines 3367–10022.
- `riskfolio_lib:23` — riskfolio/src/ParamsEstimation.py; retained lines 13415–15525.
- `skfolio:8` — docs/user_guide/covariance.rst; retained lines 2114–2174.
- `skfolio:12` — src/skfolio/metrics/_covariance.py; retained lines 2483–3248.

Choose the operation actually defined at these locations, then use the workflow to design its scientific test.
