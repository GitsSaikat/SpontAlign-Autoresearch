# Documented scope

discriminate plasma wave or instability mechanisms.

Start with the scientific question and the smallest useful result. Select exact definitions from [the source-use record](source-use.json). For a software operation, read its retained signature, parameters, return values and conventions before writing a call. For analysis, write the actual equations and assumptions, then test a known-answer case. Use context sources for interpretation and provenance records for attribution. Keep the result within the selected definition and the observed evidence.

Read [the bundled definition units](documented-definitions.json) for these exact locations.

## Definitions to inspect

- `plasmapy:11` — docs/notebooks/dispersion/stix_dispersion.ipynb; retained lines 2388–2988.
- `plasmapy:12` — src/plasmapy/dispersion/analytical/stix_.py; retained lines 3294–3585.
- `warpx:10` — Docs/source/theory/amr.rst; retained lines 4831–4906.
- `warpx:11` — Docs/source/theory/models_algorithms/darwin_solver.rst; retained lines 4212–4356.
- `scipy:21` — doc/source/tutorial/sparse.rst; retained lines 5072–5303.
- `scipy:12` — scipy/integrate/_ivp/tests/test_rk.py; retained lines 7262–7314.

Choose the operation actually defined at these locations, then use the workflow to design its scientific test.
