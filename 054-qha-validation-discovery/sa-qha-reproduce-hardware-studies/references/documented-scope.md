# Documented scope

reproduce device or architecture results with traceable model and fabrication assumptions.

Start with the scientific question and the smallest useful result. Select exact definitions from [the source-use record](source-use.json). For a software operation, read its retained signature, parameters, return values and conventions before writing a call. For analysis, write the actual equations and assumptions, then test a known-answer case. Use context sources for interpretation and provenance records for attribution. Keep the result within the selected definition and the observed evidence.

Read [the bundled definition units](documented-definitions.json) for these exact locations.

## Definitions to inspect

- `qtcad-0537` — 1.5.1. Preamble, file paths, and base simulation parameters; retained lines 32087–32137.
- `scqubits-0190` — Example Floquet Simulation; retained lines 18778–18836.
- `kqcircuits-0119` — kqcircuits.simulations.epr.example; retained lines 6792–6847.
- `qtcad-0563` — 2.5.1. Preamble, file paths and base simulation parameters; retained lines 33305–33363.
- `scqubits-0163` — Branch types and parameters:; retained lines 17912–17919.

Choose the operation actually defined at these locations, then use the workflow to design its scientific test.

## Context to read

- `qutip-0500` — Example: Constructing composite Hamiltonians.
- `pyepr-0032` — [Example 1 — Full HFSS-to-Hamiltonian pipeline](#id1).
