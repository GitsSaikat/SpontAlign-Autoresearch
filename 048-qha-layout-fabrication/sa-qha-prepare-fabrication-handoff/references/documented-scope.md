# Documented scope

produce a reviewable fabrication or solver handoff with preserved provenance and assumptions.

Start with the scientific question and the smallest useful result. Select exact definitions from [the source-use record](source-use.json). For a software operation, read its retained signature, parameters, return values and conventions before writing a call. For analysis, write the actual equations and assumptions, then test a known-answer case. Use context sources for interpretation and provenance records for attribution. Keep the result within the selected definition and the observed evidence.

Read [the bundled definition units](documented-definitions.json) for these exact locations.

## Definitions to inspect

- `kqcircuits-0341` — Mask export; retained lines 14586–14606.
- `qtcad-0541` — 1.5.5. Running the simulation; retained lines 32361–32411.
- `meep-0320` — GDS Import; retained lines 9372–9426.

Choose the operation actually defined at these locations, then use the workflow to design its scientific test.

## Context to read

- `kqcircuits-0351` — Exported simulation structure.
- `gdsfactory-1793` — Die and mask assembly.
- `gdsfactory-1668` — Write GDS / OASIS / STL.
- `meep-0141` — Does Meep support importing GDS files?.
