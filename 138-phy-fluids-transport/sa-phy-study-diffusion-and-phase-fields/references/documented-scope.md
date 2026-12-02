# Documented scope

test transport and phase-field mechanisms with conservation and scale checks.

Start with the scientific question and the smallest useful result. Select exact definitions from [the source-use record](source-use.json). For a software operation, read its retained signature, parameters, return values and conventions before writing a call. For analysis, write the actual equations and assumptions, then test a known-answer case. Use context sources for interpretation and provenance records for attribution. Keep the result within the selected definition and the observed evidence.

Read [the bundled definition units](documented-definitions.json) for these exact locations.

## Definitions to inspect

- `dolfinx:7` — python/demo/demo_cahn-hilliard.py; retained lines 928–1302.
- `dolfinx:11` — cpp/demo/mixed_poisson/main.cpp; retained lines 1303–1708.

Choose the operation actually defined at these locations, then use the workflow to design its scientific test.

## Context to read

- `fipy:25` — docs/source/figures/examples/cahnHilliard/.gitignore.
- `fipy:31` — docs/source/figures/examples/cahnHilliard/mesh3D.pdf.
