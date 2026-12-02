# Documented scope

search photonic geometries while testing gradient correctness, fabrication limits, and numerical artifacts.

Start with the scientific question and the smallest useful result. Select exact definitions from [the source-use record](source-use.json). For a software operation, read its retained signature, parameters, return values and conventions before writing a call. For analysis, write the actual equations and assumptions, then test a known-answer case. Use context sources for interpretation and provenance records for attribution. Keep the result within the selected definition and the observed evidence.

Read [the bundled definition units](documented-definitions.json) for these exact locations.

## Definitions to inspect

- `meep-0278` — Shape Optimization of a Multilayer Stack; retained lines 5481–5925.
- `meep-0169` — Does Meep support photonics inverse design?; retained lines 2363–2367.
- `gdsfactory-1794` — Design for Test; retained lines 40087–40107.

Choose the operation actually defined at these locations, then use the workflow to design its scientific test.

## Context to read

- `pyepr-0159` — Introduction: The Key Players in Superconducting Qubit Design.
- `pyepr-0097` — [AEDT 2024.1 creates a Hybrid design unexpectedly](#id8).
- `gdsfactory-1760` — Step-resolution.
- `qtcad-0550` — 4.5.2. Creating the design object.
