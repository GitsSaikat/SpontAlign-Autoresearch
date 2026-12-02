# Documented scope

evaluate turbulence or transport closures against discriminating evidence.

Start with the scientific question and the smallest useful result. Select exact definitions from [the source-use record](source-use.json). For a software operation, read its retained signature, parameters, return values and conventions before writing a call. For analysis, write the actual equations and assumptions, then test a known-answer case. Use context sources for interpretation and provenance records for attribution. Keep the result within the selected definition and the observed evidence.

Read [the bundled definition units](documented-definitions.json) for these exact locations.

## Definitions to inspect

- `openfoam:55` — /openfoam/user-guide-v13/turbulence; retained lines 5835–6305.
- `openfoam:26` — applications/modules/XiFluid/XiModels/transport/transport.C; retained lines 2571–2757.
- `dedalus:26` — docs/pages/examples/images/poisson.pdf; retained lines 910–929.
- `scipy:12` — scipy/integrate/_ivp/tests/test_rk.py; retained lines 7262–7314.
- `scipy:21` — doc/source/tutorial/sparse.rst; retained lines 5072–5303.

Choose the operation actually defined at these locations, then use the workflow to design its scientific test.

## Context to read

- `dedalus:19` — docs/pages/examples/images/kdv_burgers.pdf.
