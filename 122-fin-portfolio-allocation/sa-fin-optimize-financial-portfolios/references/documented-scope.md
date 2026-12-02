# Documented scope

solve portfolio allocations with verified objectives and feasible constraints.

Start with the scientific question and the smallest useful result. Select exact definitions from [the source-use record](source-use.json). For a software operation, read its retained signature, parameters, return values and conventions before writing a call. For analysis, write the actual equations and assumptions, then test a known-answer case. Use context sources for interpretation and provenance records for attribution. Keep the result within the selected definition and the observed evidence.

Read [the bundled definition units](documented-definitions.json) for these exact locations.

## Definitions to inspect

- `pyportfolioopt:10` — pypfopt/efficient_frontier/efficient_cdar.py; retained lines 2209–2482.
- `pyportfolioopt:11` — pypfopt/efficient_frontier/efficient_cvar.py; retained lines 2495–2775.
- `riskfolio_lib:26` — examples/Tutorial 25 - Constraints on Maximum Number of Assets.ipynb; retained lines 16067–16392.
- `riskfolio_lib:25` — examples/Tutorial 20 - Constraints on Return and Risk Measures.ipynb; retained lines 15613–16054.
- `cvxpy:8` — cvxpy/constraints/cones.py; retained lines 894–991.
- `cvxpy:2` — README.md; retained lines 235–393.
- `portfolioanalytics:15` — R/constraints.R; retained lines 1877–3173.
- `portfolioanalytics:9` — man/add.objective.Rd; retained lines 1053–1164.

Choose the operation actually defined at these locations, then use the workflow to design its scientific test.
