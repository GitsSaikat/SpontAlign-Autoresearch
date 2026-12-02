# Documented scope

check finance calculations against independent identities and tiny cases.

Start with the scientific question and the smallest useful result. Select exact definitions from [the source-use record](source-use.json). For a software operation, read its retained signature, parameters, return values and conventions before writing a call. For analysis, write the actual equations and assumptions, then test a known-answer case. Use context sources for interpretation and provenance records for attribution. Keep the result within the selected definition and the observed evidence.

Read [the bundled definition units](documented-definitions.json) for these exact locations.

## Definitions to inspect

- `quantlib:19` — test-suite/cashflows.cpp; retained lines 12201–13475.
- `financepy:47` — financepy/models/bk_tree.py; retained lines 17609–18858.
- `performanceanalytics:6` — vignettes/portfolio_returns.Rnw; retained lines 383–660.
- `performanceanalytics:7` — inst/doc/portfolio_returns.R; retained lines 673–821.

Choose the operation actually defined at these locations, then use the workflow to design its scientific test.

## Context to read

- `quantlib:16` — ql/cashflow.cpp.
- `financepy:7` — examples/notebooks/products/bonds/data/giltBondPrices.txt.
