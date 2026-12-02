# Documented scope

test a proposed financial mechanism without overfitting a strategy search.

Start with the scientific question and the smallest useful result. Select exact definitions from [the source-use record](source-use.json). For a software operation, read its retained signature, parameters, return values and conventions before writing a call. For analysis, write the actual equations and assumptions, then test a known-answer case. Use context sources for interpretation and provenance records for attribution. Keep the result within the selected definition and the observed evidence.

Read [the bundled definition units](documented-definitions.json) for these exact locations.

## Definitions to inspect

- `backtesting_py:11` — doc/examples/Strategies Library.ipynb; retained lines 2591–2722.
- `backtesting_py:12` — doc/examples/Strategies Library.py; retained lines 2735–2843.
- `vectorbt:8` — examples/StopSignals.ipynb; retained lines 2426–3131.
- `vectorbt:9` — examples/TelegramSignals.ipynb; retained lines 3144–3417.
- `skfolio:34` — src/skfolio/model_selection/_validation.py; retained lines 11824–12777.
- `skfolio:13` — docs/user_guide/factor_models.rst; retained lines 3261–6526.

Choose the operation actually defined at these locations, then use the workflow to design its scientific test.
