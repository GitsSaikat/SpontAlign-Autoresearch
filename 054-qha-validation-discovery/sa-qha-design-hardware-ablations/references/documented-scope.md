# Documented scope

test why a hardware design or control change improves a scientific outcome.

Start with the scientific question and the smallest useful result. Select exact definitions from [the source-use record](source-use.json). For a software operation, read its retained signature, parameters, return values and conventions before writing a call. For analysis, write the actual equations and assumptions, then test a known-answer case. Use context sources for interpretation and provenance records for attribution. Keep the result within the selected definition and the observed evidence.

Read [the bundled definition units](documented-definitions.json) for these exact locations.

## Definitions to inspect

- `sqcircuit-0006` — Circuit; retained lines 95–497.
- `scqubits-0206` — Charge-coupled impedance noise; retained lines 19336–19380.
- `scqubits-0212` — Basic coherence time calculations: noise channels; retained lines 19547–19664.

Choose the operation actually defined at these locations, then use the workflow to design its scientific test.

## Context to read

- `qtcad-0923` — 17.7. Mesh asymmetry and convergence.
- `qtcad-0784` — 19.8. Convergence analysis.
- `pyepr-0106` — [Convergence plot raises `ValueError: Data has no positive values`](#id19).
- `meep-0502` — Improving Temporal Convergence.
