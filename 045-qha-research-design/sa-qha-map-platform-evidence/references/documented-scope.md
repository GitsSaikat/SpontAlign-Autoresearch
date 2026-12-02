# Documented scope

identify hardware research gaps under comparable physical and fabrication assumptions.

Start with the scientific question and the smallest useful result. Select exact definitions from [the source-use record](source-use.json). For a software operation, read its retained signature, parameters, return values and conventions before writing a call. For analysis, write the actual equations and assumptions, then test a known-answer case. Use context sources for interpretation and provenance records for attribution. Keep the result within the selected definition and the observed evidence.

Read [the bundled definition units](documented-definitions.json) for these exact locations.

## Definitions to inspect

- `meep-0169` — Does Meep support photonics inverse design?; retained lines 2363–2367.
- `scqubits-0693` — scqubits.utils.plot\_utils.despine\_axes; retained lines 44193–44202.
- `gdsfactory-1770` — Optimal superconducting curves; retained lines 38146–38213.

Choose the operation actually defined at these locations, then use the workflow to design its scientific test.

## Context to read

- `pyepr-0159` — Introduction: The Key Players in Superconducting Qubit Design.
- `sqcircuit-0002` — Superconducting Quantum Circuits in Python.
- `sqcircuit-0023` — Inductively Shunted Superconducting Circuits.
- `pyepr-0145` — Introduction: Dielectric Loss in Superconducting Qubits.
