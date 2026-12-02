# Documented scope

test whether portfolio choices survive uncertainty and objective changes.

Start with the scientific question and the smallest useful result. Select exact definitions from [the source-use record](source-use.json). For a software operation, read its retained signature, parameters, return values and conventions before writing a call. For analysis, write the actual equations and assumptions, then test a known-answer case. Use context sources for interpretation and provenance records for attribution. Keep the result within the selected definition and the observed evidence.

Read [the bundled definition units](documented-definitions.json) for these exact locations.

## Definitions to inspect

- `riskfolio_lib:10` — docs/source/riskfoliolib/portfolio.rst; retained lines 2125–2732.
- `riskfolio_lib:13` — riskfolio/src/Portfolio.py; retained lines 3367–10022.
- `skfolio:19` — examples/mean_risk/plot_9_uncertainty_set.py; retained lines 7067–7299.
- `skfolio:18` — docs/user_guide/uncertainty_set.rst; retained lines 6922–7054.
- `cvxportfolio:44` — examples/risk_models.py; retained lines 10632–10801.

Choose the operation actually defined at these locations, then use the workflow to design its scientific test.

## Context to read

- `cvxportfolio:30` — docs/examples/risk_models.rst.
