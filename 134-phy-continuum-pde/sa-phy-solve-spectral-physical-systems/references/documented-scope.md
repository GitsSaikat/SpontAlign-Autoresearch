# Documented scope

study PDE dynamics with controlled spectral truncation.

Start with the scientific question and the smallest useful result. Select exact definitions from [the source-use record](source-use.json). For a software operation, read its retained signature, parameters, return values and conventions before writing a call. For analysis, write the actual equations and assumptions, then test a known-answer case. Use context sources for interpretation and provenance records for attribution. Keep the result within the selected definition and the observed evidence.

Read [the bundled definition units](documented-definitions.json) for these exact locations.

## Definitions to inspect

- `dedalus:12` — dedalus/core/field.py; retained lines 5516–6577.
- `scipy:12` — scipy/integrate/_ivp/tests/test_rk.py; retained lines 7262–7314.

Choose the operation actually defined at these locations, then use the workflow to design its scientific test.

## Context to read

- `dedalus:19` — docs/pages/examples/images/kdv_burgers.pdf.
- `scipy:52` — doc/source/tutorial/examples/signal_SpectralAnalysis_PeriodogramWelch.py.
