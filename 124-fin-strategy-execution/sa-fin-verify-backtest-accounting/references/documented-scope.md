# Documented scope

check trading simulation cash, positions and P&L.

Start with the scientific question and the smallest useful result. Select exact definitions from [the source-use record](source-use.json). For a software operation, read its retained signature, parameters, return values and conventions before writing a call. For analysis, write the actual equations and assumptions, then test a known-answer case. Use context sources for interpretation and provenance records for attribution. Keep the result within the selected definition and the observed evidence.

Read [the bundled definition units](documented-definitions.json) for these exact locations.

## Definitions to inspect

- `backtesting_py:7` — doc/examples/Quick Start User Guide.py; retained lines 1539–1772.
- `backtesting_py:8` — doc/examples/Quick Start User Guide.ipynb; retained lines 1785–2184.
- `backtrader:20` — docs/commission-schemes/strategy-with-commission.py; retained lines 4535–4649.
- `backtrader:16` — docs/order_target/order_target.rst; retained lines 3794–4075.
- `vectorbt:11` — vectorbt/portfolio/orders.py; retained lines 4761–5178.
- `vectorbt:2` — README.md; retained lines 249–657.

Choose the operation actually defined at these locations, then use the workflow to design its scientific test.
