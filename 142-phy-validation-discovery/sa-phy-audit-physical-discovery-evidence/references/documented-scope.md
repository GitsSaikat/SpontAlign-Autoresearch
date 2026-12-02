# Documented scope

match physics claims to the strongest evidence actually obtained.

Start with the scientific question and the smallest useful result. Select exact definitions from [the source-use record](source-use.json). For a software operation, read its retained signature, parameters, return values and conventions before writing a call. For analysis, write the actual equations and assumptions, then test a known-answer case. Use context sources for interpretation and provenance records for attribution. Keep the result within the selected definition and the observed evidence.

Read [the bundled definition units](documented-definitions.json) for these exact locations.

## Definitions to inspect

- `scipy:12` — scipy/integrate/_ivp/tests/test_rk.py; retained lines 7262–7314.
- `scipy:21` — doc/source/tutorial/sparse.rst; retained lines 5072–5303.
- `iminuit:12` — doc/notebooks/correlated_data.ipynb; retained lines 808–931.
- `iminuit:5` — doc/notebooks/cost_functions.ipynb; retained lines 1150–1762.
- `root:18` — tutorials/roofit/roostats/IntervalExamples.C; retained lines 55–256.

Choose the operation actually defined at these locations, then use the workflow to design its scientific test.

## Context to read

- `root:69` — roofit/roostats/inc/RooStats/ModelConfig.h.
