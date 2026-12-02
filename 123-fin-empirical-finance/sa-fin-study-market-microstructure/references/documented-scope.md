# Documented scope

investigate liquidity, jumps and intraday financial mechanisms.

Start with the scientific question and the smallest useful result. Select exact definitions from [the source-use record](source-use.json). For a software operation, read its retained signature, parameters, return values and conventions before writing a call. For analysis, write the actual equations and assumptions, then test a known-answer case. Use context sources for interpretation and provenance records for attribution. Keep the result within the selected definition and the observed evidence.

Read [the bundled definition units](documented-definitions.json) for these exact locations.

## Definitions to inspect

- `highfrequency:4` — man/tradesCleanupUsingQuotes.Rd; retained lines 354–445.
- `highfrequency:5` — man/matchTradesQuotes.Rd; retained lines 458–519.
- `hftbacktest:10` — examples/Queue-Based Market Making in Large Tick Size Assets.ipynb; retained lines 2171–2921.
- `hftbacktest:9` — examples/Probability Queue Models.ipynb; retained lines 1768–2158.

Choose the operation actually defined at these locations, then use the workflow to design its scientific test.
