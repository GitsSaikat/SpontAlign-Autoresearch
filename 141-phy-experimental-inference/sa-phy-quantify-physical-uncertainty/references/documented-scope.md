# Documented scope

propagate correlated statistical and systematic uncertainties.

Start with the scientific question and the smallest useful result. Select exact definitions from [the source-use record](source-use.json). For a software operation, read its retained signature, parameters, return values and conventions before writing a call. For analysis, write the actual equations and assumptions, then test a known-answer case. Use context sources for interpretation and provenance records for attribution. Keep the result within the selected definition and the observed evidence.

Read [the bundled definition units](documented-definitions.json) for these exact locations.

## Definitions to inspect

- `scipy:21` — doc/source/tutorial/sparse.rst; retained lines 5072–5303.
- `scipy:12` — scipy/integrate/_ivp/tests/test_rk.py; retained lines 7262–7314.
- `pint:4` — docs/user/quantity-to.rst; retained lines 49–390.

Choose the operation actually defined at these locations, then use the workflow to design its scientific test.

## Context to read

- `uncertainties:2` — README.rst.
- `pint:10` — docs/dev/pint-convert.rst.
