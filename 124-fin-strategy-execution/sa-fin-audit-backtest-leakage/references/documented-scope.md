# Documented scope

detect future information and selection artifacts in financial backtests.

Start with the scientific question and the smallest useful result. Select exact definitions from [the source-use record](source-use.json). For a software operation, read its retained signature, parameters, return values and conventions before writing a call. For analysis, write the actual equations and assumptions, then test a known-answer case. Use context sources for interpretation and provenance records for attribution. Keep the result within the selected definition and the observed evidence.

Read [the bundled definition units](documented-definitions.json) for these exact locations.

## Definitions to inspect

- `skfolio:34` — src/skfolio/model_selection/_validation.py; retained lines 11824–12777.
- `skfolio:13` — docs/user_guide/factor_models.rst; retained lines 3261–6526.
- `edgartools:39` — docs/examples/feat004_demo_enhanced_validation.py; retained lines 17980–18264.
- `exchange_calendars:5` — docs/tutorials/sessions.ipynb; retained lines 792–1059.
- `exchange_calendars:6` — exchange_calendars/us_holidays.py; retained lines 1072–1449.

Choose the operation actually defined at these locations, then use the workflow to design its scientific test.
