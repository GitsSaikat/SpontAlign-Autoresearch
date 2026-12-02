# Documented scope

compare derivative valuation methods under explicit model assumptions.

Start with the scientific question and the smallest useful result. Select exact definitions from [the source-use record](source-use.json). For a software operation, read its retained signature, parameters, return values and conventions before writing a call. For analysis, write the actual equations and assumptions, then test a known-answer case. Use context sources for interpretation and provenance records for attribution. Keep the result within the selected definition and the observed evidence.

Read [the bundled definition units](documented-definitions.json) for these exact locations.

## Definitions to inspect

- `financepy:45` — examples/scripts/equity/example_equity_american_option_crr_tree.py; retained lines 16295–17203.
- `financepy:51` — examples/notebooks/products/equity/EQUITY_VANILLA_OPTION_ValuationAndGreeks.ipynb; retained lines 19911–20293.
- `rquantlib:6` — R/option.R; retained lines 375–494.
- `rquantlib:4` — man/AsianOption.Rd; retained lines 210–282.

Choose the operation actually defined at these locations, then use the workflow to design its scientific test.

## Context to read

- `quantlib:39` — Examples/AsianOption/AsianOption.cpp.
- `quantlib:61` — Examples/EquityOption/EquityOption.cpp.
