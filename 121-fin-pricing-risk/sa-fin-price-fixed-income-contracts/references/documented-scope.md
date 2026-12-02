# Documented scope

value bonds and swaps with transparent cash-flow accounting.

Start with the scientific question and the smallest useful result. Select exact definitions from [the source-use record](source-use.json). For a software operation, read its retained signature, parameters, return values and conventions before writing a call. For analysis, write the actual equations and assumptions, then test a known-answer case. Use context sources for interpretation and provenance records for attribution. Keep the result within the selected definition and the observed evidence.

Read [the bundled definition units](documented-definitions.json) for these exact locations.

## Definitions to inspect

- `quantlib:49` — test-suite/creditdefaultswap.cpp; retained lines 20843–21926.
- `rateslib:15` — python/rateslib/instruments/bonds/protocols/ytm.py; retained lines 10714–11129.
- `rateslib:16` — python/rateslib/instruments/fx_swap.py; retained lines 11142–11742.
- `rquantlib:10` — R/bond.R; retained lines 862–1586.
- `rquantlib:7` — man/Bond.Rd; retained lines 507–635.

Choose the operation actually defined at these locations, then use the workflow to design its scientific test.

## Context to read

- `quantlib:29` — Examples/Bonds/Bonds.cpp.
