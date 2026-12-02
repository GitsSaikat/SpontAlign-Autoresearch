# Documented scope

combine analytic, reduced, field and experimental models without hiding their discrepancies.

Start with the scientific question and the smallest useful result. Select exact definitions from [the source-use record](source-use.json). For a software operation, read its retained signature, parameters, return values and conventions before writing a call. For analysis, write the actual equations and assumptions, then test a known-answer case. Use context sources for interpretation and provenance records for attribution. Keep the result within the selected definition and the observed evidence.

Read [the bundled definition units](documented-definitions.json) for these exact locations.

## Definitions to inspect

- `meep-0243` — Optimization Studies of Parallel Simulations; retained lines 3773–3780.
- `kqcircuits-0384` — kqcircuits.simulations.export.elmer.mesh\_size\_helpers; retained lines 16811–16835.
- `qtcad-0760` — 23.13.1. Simulation; retained lines 42281–42363.
- `kqcircuits-0382` — kqcircuits.simulations.export.elmer.elmer\_solution; retained lines 16449–16720.

Choose the operation actually defined at these locations, then use the workflow to design its scientific test.

## Context to read

- `qtcad-1009` — 4.4. Mesh construction—Requirements for NEGF simulations.
- `palace-0211` — [Mesh refinement](#Mesh-refinement).
- `palace-0210` — [Supported mesh formats](#Supported-mesh-formats).
