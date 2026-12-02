# Documented scope

construct consistent multiphysics couplings.

Start with the scientific question and the smallest useful result. Select exact definitions from [the source-use record](source-use.json). For a software operation, read its retained signature, parameters, return values and conventions before writing a call. For analysis, write the actual equations and assumptions, then test a known-answer case. Use context sources for interpretation and provenance records for attribution. Keep the result within the selected definition and the observed evidence.

Read [the bundled definition units](documented-definitions.json) for these exact locations.

## Definitions to inspect

- `dolfinx:9` — python/demo/demo_scattering-boundary-conditions.py; retained lines 3559–4370.
- `dolfinx:11` — cpp/demo/mixed_poisson/main.cpp; retained lines 1303–1708.
- `mfem:6` — examples/ex1p.cpp; retained lines 165–517.
- `mfem:29` — miniapps/autodiff/seq_example.cpp; retained lines 518–1005.
- `fipy:22` — fipy/boundaryConditions/fixedFlux.py; retained lines 5475–5575.

Choose the operation actually defined at these locations, then use the workflow to design its scientific test.

## Context to read

- `fipy:19` — docs/source/figures/examples/phase/binary/coupled-stationary.pdf.
