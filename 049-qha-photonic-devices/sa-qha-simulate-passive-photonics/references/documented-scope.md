# Documented scope

model waveguides, cavities, and couplers with physically validated field calculations.

Start with the scientific question and the smallest useful result. Select exact definitions from [the source-use record](source-use.json). For a software operation, read its retained signature, parameters, return values and conventions before writing a call. For analysis, write the actual equations and assumptions, then test a known-answer case. Use context sources for interpretation and provenance records for attribution. Keep the result within the selected definition and the observed evidence.

Read [the bundled definition units](documented-definitions.json) for these exact locations.

## Definitions to inspect

- `meep-0380` — Mode Decomposition; retained lines 16297–16391.

Choose the operation actually defined at these locations, then use the workflow to design its scientific test.

## Context to read

- `meep-0127` — Why are the fields not being absorbed by the PML?.
- `scqubits-0047` — Example 1: fluxonium coupled to resonator.
- `pyepr-0192` — Tutorial 5: Generic Junction Potential and Fluxonium EPR.
- `scqubits-0288` — scqubits.core.fluxonium.
- `kqcircuits-0052` — kqcircuits.elements.fluxlines.
- `pyepr-0208` — Zero-point flux fluctuation `phi_zpf`.
