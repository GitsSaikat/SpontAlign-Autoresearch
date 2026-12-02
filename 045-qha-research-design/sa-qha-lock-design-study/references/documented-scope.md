# Documented scope

prespecify a fair simulation or hardware-design comparison and its claim gate.

Start with the scientific question and the smallest useful result. Select exact definitions from [the source-use record](source-use.json). For a software operation, read its retained signature, parameters, return values and conventions before writing a call. For analysis, write the actual equations and assumptions, then test a known-answer case. Use context sources for interpretation and provenance records for attribution. Keep the result within the selected definition and the observed evidence.

Read [the bundled definition units](documented-definitions.json) for these exact locations.

## Definitions to inspect

- `scqubits-0164` — Inputting branch parameters using physical units; retained lines 17920–17945.
- `qtcad-1307` — 4.3.3. Simulation parameters; retained lines 73103–73148.
- `qtcad-0537` — 1.5.1. Preamble, file paths, and base simulation parameters; retained lines 32087–32137.
- `palace-0178` — [Tuning parameters](#Tuning-parameters); retained lines 5208–5218.
- `palace-0215` — [Resolved configuration record](#Resolved-configuration-record); retained lines 5939–5948.
- `kqcircuits-0119` — kqcircuits.simulations.epr.example; retained lines 6792–6847.
- `kqcircuits-0378` — kqcircuits.simulations.export.cross\_section.cross\_section\_export; retained lines 16175–16235.

Choose the operation actually defined at these locations, then use the workflow to design its scientific test.
