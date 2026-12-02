# Documented scope

check calculations and chemical data operations before interpreting results.

Start with the scientific question and the smallest useful result. Select exact definitions from [the source-use record](source-use.json). For a software operation, read its retained signature, parameters, return values and conventions before writing a call. For analysis, write the actual equations and assumptions, then test a known-answer case. Use context sources for interpretation and provenance records for attribution. Keep the result within the selected definition and the observed evidence.

Read [the bundled definition units](documented-definitions.json) for these exact locations.

## Definitions to inspect

- `numpy:10` — doc/source/reference/random/c-api.rst; retained lines 72–270.
- `numpy:16` — numpy/conftest.py; retained lines 4847–5114.
- `scipy:8` — doc/source/tutorial/integrate.rst; retained lines 4312–5099.
- `scipy:9` — scipy/integrate/_bvp.py; retained lines 5158–6330.
- `ase:9` — doc/ase/units.rst; retained lines 2506–2593.
- `ase:10` — ase/units.py; retained lines 7689–8004.

Choose the operation actually defined at these locations, then use the workflow to design its scientific test.
