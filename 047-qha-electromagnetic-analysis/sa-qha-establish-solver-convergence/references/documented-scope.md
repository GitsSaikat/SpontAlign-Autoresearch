# Documented scope

separate discretization and truncation artifacts from physical hardware effects.

Start with the scientific question and the smallest useful result. Select exact definitions from [the source-use record](source-use.json). For a software operation, read its retained signature, parameters, return values and conventions before writing a call. For analysis, write the actual equations and assumptions, then test a known-answer case. Use context sources for interpretation and provenance records for attribution. Keep the result within the selected definition and the observed evidence.

Read [the bundled definition units](documented-definitions.json) for these exact locations.

## Definitions to inspect

- `qtcad-0687` — 3.4.4. Setting up the adaptive-mesh Poisson solver; retained lines 38864–38890.

Choose the operation actually defined at these locations, then use the workflow to design its scientific test.

## Context to read

- `palace-0154` — [Mesh convergence](#Mesh-convergence).
- `scqubits-0150` — Truncation, cutoffs and convergence.
- `scqubits-0148` — Bases, truncation, and convergence.
- `qtcad-0923` — 17.7. Mesh asymmetry and convergence.
- `meep-0147` — Checking convergence.
- `pyepr-0069` — [Step 5 — Mesh refinement](#id6).
