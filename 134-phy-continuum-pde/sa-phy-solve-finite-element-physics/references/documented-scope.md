# Documented scope

compare finite-element solutions with verified physical observables.

Start with the scientific question and the smallest useful result. Select exact definitions from [the source-use record](source-use.json). For a software operation, read its retained signature, parameters, return values and conventions before writing a call. For analysis, write the actual equations and assumptions, then test a known-answer case. Use context sources for interpretation and provenance records for attribution. Keep the result within the selected definition and the observed evidence.

Read [the bundled definition units](documented-definitions.json) for these exact locations.

## Definitions to inspect

- `dolfinx:11` — cpp/demo/mixed_poisson/main.cpp; retained lines 1303–1708.
- `dolfinx:5` — python/demo/demo_poisson.py; retained lines 1807–2019.
- `dealii:27` — examples/step-37/doc/intro.dox; retained lines 5559–6128.
- `dealii:6` — examples/step-3/doc/intro.dox; retained lines 4410–4936.
- `mfem:6` — examples/ex1p.cpp; retained lines 165–517.
- `mfem:5` — examples/ex1.cpp; retained lines 1635–1946.

Choose the operation actually defined at these locations, then use the workflow to design its scientific test.
