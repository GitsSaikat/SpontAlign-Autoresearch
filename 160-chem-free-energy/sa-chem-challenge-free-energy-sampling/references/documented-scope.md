# Documented scope

test whether an apparent free-energy result survives consequential sampling failures.

Start with the scientific question and the smallest useful result. Select exact definitions from [the source-use record](source-use.json). For a software operation, read its retained signature, parameters, return values and conventions before writing a call. For analysis, write the actual equations and assumptions, then test a known-answer case. Use context sources for interpretation and provenance records for attribution. Keep the result within the selected definition and the observed evidence.

Read [the bundled definition units](documented-definitions.json) for these exact locations.

## Definitions to inspect

- `alchemlyb:12` — docs/visualisation/alchemlyb.visualisation.plot_mbar_overlap_matrix.rst; retained lines 425–450.
- `pymbar:11` — examples/umbrella-sampling-fes/umbrella-sampling.py; retained lines 57–244.
- `pymbar:10` — examples/umbrella-sampling-fes/umbrella-sampling-advanced-fes.py; retained lines 245–764.

Choose the operation actually defined at these locations, then use the workflow to design its scientific test.

## Context to read

- `alchemlyb:13` — docs/convergence.rst.
- `openfe:8` — docs/guide/results/simulation_health.rst.
- `openfe:7` — docs/guide/protocols/index.rst.
