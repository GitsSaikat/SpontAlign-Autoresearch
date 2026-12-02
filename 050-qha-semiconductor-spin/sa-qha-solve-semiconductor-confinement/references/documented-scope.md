# Documented scope

model electrostatics and quantum confinement with validated device assumptions.

Start with the scientific question and the smallest useful result. Select exact definitions from [the source-use record](source-use.json). For a software operation, read its retained signature, parameters, return values and conventions before writing a call. For analysis, write the actual equations and assumptions, then test a known-answer case. Use context sources for interpretation and provenance records for attribution. Keep the result within the selected definition and the observed evidence.

Read [the bundled definition units](documented-definitions.json) for these exact locations.

## Definitions to inspect

- `qtcad-0675` — 4.4.4. Setting up the adaptive-mesh Poisson solver; retained lines 38322–38368.
- `qtcad-0676` — 4.5. Solving the Poisson and Schrödinger equations; retained lines 38369–38513.

Choose the operation actually defined at these locations, then use the workflow to design its scientific test.

## Context to read

- `palace-0204` — [Periodic boundary](#Periodic-boundary).
- `palace-0210` — [Supported mesh formats](#Supported-mesh-formats).
- `meep-0164` — Is it possible to specify the boundary conditions independently?.
- `meep-0493` — Boundary Effects.
- `pyepr-0069` — [Step 5 — Mesh refinement](#id6).
