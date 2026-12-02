# Documented scope

verify gradients and sensitivities in physical inference or design.

Start with the scientific question and the smallest useful result. Select exact definitions from [the source-use record](source-use.json). For a software operation, read its retained signature, parameters, return values and conventions before writing a call. For analysis, write the actual equations and assumptions, then test a known-answer case. Use context sources for interpretation and provenance records for attribution. Keep the result within the selected definition and the observed evidence.

Read [the bundled definition units](documented-definitions.json) for these exact locations.

## Definitions to inspect

- `jax:15` — docs/notebooks/Custom_derivative_rules_for_Python_code.md; retained lines 3877–5114.
- `jax:16` — docs/hijax_custom_derivatives.py; retained lines 5437–6542.
- `sympy:7` — doc/src/guides/assumptions.rst; retained lines 6158–7589.
- `sympy:13` — doc/src/tutorials/intro-tutorial/calculus.rst; retained lines 3114–3559.
- `scipy:12` — scipy/integrate/_ivp/tests/test_rk.py; retained lines 7262–7314.
- `scipy:21` — doc/source/tutorial/sparse.rst; retained lines 5072–5303.

Choose the operation actually defined at these locations, then use the workflow to design its scientific test.
