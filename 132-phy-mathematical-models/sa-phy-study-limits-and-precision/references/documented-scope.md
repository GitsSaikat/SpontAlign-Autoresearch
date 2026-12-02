# Documented scope

separate asymptotic physics from floating-point or cancellation artifacts.

Start with the scientific question and the smallest useful result. Select exact definitions from [the source-use record](source-use.json). For a software operation, read its retained signature, parameters, return values and conventions before writing a call. For analysis, write the actual equations and assumptions, then test a known-answer case. Use context sources for interpretation and provenance records for attribution. Keep the result within the selected definition and the observed evidence.

Read [the bundled definition units](documented-definitions.json) for these exact locations.

## Definitions to inspect

- `mpmath:5` — docs/contexts.rst; retained lines 60–439.
- `scipy:12` — scipy/integrate/_ivp/tests/test_rk.py; retained lines 7262–7314.
- `scipy:21` — doc/source/tutorial/sparse.rst; retained lines 5072–5303.
- `numpy:12` — doc/source/user/basics.broadcasting.rst; retained lines 2501–2824.
- `numpy:24` — numpy/_core/tests/test_casting_floatingpoint_errors.py; retained lines 3266–3441.

Choose the operation actually defined at these locations, then use the workflow to design its scientific test.

## Context to read

- `mpmath:7` — docs/calculus/integration.rst.
