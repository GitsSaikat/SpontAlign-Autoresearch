# Documented scope

separate numerical error sources before physical claims.

Start with the scientific question and the smallest useful result. Select exact definitions from [the source-use record](source-use.json). For a software operation, read its retained signature, parameters, return values and conventions before writing a call. For analysis, write the actual equations and assumptions, then test a known-answer case. Use context sources for interpretation and provenance records for attribution. Keep the result within the selected definition and the observed evidence.

Read [the bundled definition units](documented-definitions.json) for these exact locations.

## Definitions to inspect

- `scipy:12` — scipy/integrate/_ivp/tests/test_rk.py; retained lines 7262–7314.
- `scipy:21` — doc/source/tutorial/sparse.rst; retained lines 5072–5303.
- `mpmath:5` — docs/contexts.rst; retained lines 60–439.
- `slepc_slepc4py:20` — doc/source/documentation/manual/eps.md; retained lines 2581–3539.
- `slepc_slepc4py:21` — include/slepceps.h; retained lines 4345–5686.

Choose the operation actually defined at these locations, then use the workflow to design its scientific test.

## Context to read

- `mpmath:7` — docs/calculus/integration.rst.
