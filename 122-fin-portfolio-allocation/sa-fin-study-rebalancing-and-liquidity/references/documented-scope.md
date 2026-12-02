# Documented scope

compare dynamic allocation policies under realistic trading frictions.

Start with the scientific question and the smallest useful result. Select exact definitions from [the source-use record](source-use.json). For a software operation, read its retained signature, parameters, return values and conventions before writing a call. For analysis, write the actual equations and assumptions, then test a known-answer case. Use context sources for interpretation and provenance records for attribution. Keep the result within the selected definition and the observed evidence.

Read [the bundled definition units](documented-definitions.json) for these exact locations.

## Definitions to inspect

- `skfolio:35` — docs/user_guide/backtesting_and_evaluation.rst; retained lines 12790–13363.
- `skfolio:78` — examples/factor_models/plot_alpha_factor_neutral_portfolio.py; retained lines 15578–16378.
- `portfolioanalytics:15` — R/constraints.R; retained lines 1877–3173.
- `portfolioanalytics:6` — inst/doc/portfolio_vignette.R; retained lines 374–956.

Choose the operation actually defined at these locations, then use the workflow to design its scientific test.

## Context to read

- `cvxportfolio:12` — docs/costs.rst.
- `cvxportfolio:13` — docs/examples/market_neutral_nocosts.rst.
