# Documented scope

translate governing PDEs into consistent weak formulations.

Start with the scientific question and the smallest useful result. Select exact definitions from [the source-use record](source-use.json). For a software operation, read its retained signature, parameters, return values and conventions before writing a call. For analysis, write the actual equations and assumptions, then test a known-answer case. Use context sources for interpretation and provenance records for attribution. Keep the result within the selected definition and the observed evidence.

Read [the bundled definition units](documented-definitions.json) for these exact locations.

## Definitions to inspect

- `dolfinx:9` — python/demo/demo_scattering-boundary-conditions.py; retained lines 3559–4370.
- `dolfinx:11` — cpp/demo/mixed_poisson/main.cpp; retained lines 1303–1708.
- `sympy:13` — doc/src/tutorials/intro-tutorial/calculus.rst; retained lines 3114–3559.
- `sympy:7` — doc/src/guides/assumptions.rst; retained lines 6158–7589.
- `dealii:6` — examples/step-3/doc/intro.dox; retained lines 4410–4936.
- `dealii:15` — examples/step-6/doc/results.dox; retained lines 4937–5558.

Choose the operation actually defined at these locations, then use the workflow to design its scientific test.
