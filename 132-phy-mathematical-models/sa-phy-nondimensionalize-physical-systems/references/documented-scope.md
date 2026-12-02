# Documented scope

identify controlling scales and dimensionless physical regimes.

Start with the scientific question and the smallest useful result. Select exact definitions from [the source-use record](source-use.json). For a software operation, read its retained signature, parameters, return values and conventions before writing a call. For analysis, write the actual equations and assumptions, then test a known-answer case. Use context sources for interpretation and provenance records for attribution. Keep the result within the selected definition and the observed evidence.

Read [the bundled definition units](documented-definitions.json) for these exact locations.

## Definitions to inspect

- `sympy:7` — doc/src/guides/assumptions.rst; retained lines 6158–7589.
- `sympy:13` — doc/src/tutorials/intro-tutorial/calculus.rst; retained lines 3114–3559.
- `pint:4` — docs/user/quantity-to.rst; retained lines 49–390.
- `pint:13` — docs/user/angular_frequency.rst; retained lines 517–618.
- `scipy:14` — doc/source/tutorial/examples/optimize_global_1.py; retained lines 3390–3448.
- `scipy:47` — doc/source/tutorial/examples/optimize_global_2.py; retained lines 2656–2689.

Choose the operation actually defined at these locations, then use the workflow to design its scientific test.
