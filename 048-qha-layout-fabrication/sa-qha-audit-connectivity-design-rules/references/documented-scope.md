# Documented scope

check physical layout intent against ports, nets, geometry, and process constraints.

Start with the scientific question and the smallest useful result. Select exact definitions from [the source-use record](source-use.json). For a software operation, read its retained signature, parameters, return values and conventions before writing a call. For analysis, write the actual equations and assumptions, then test a known-answer case. Use context sources for interpretation and provenance records for attribution. Keep the result within the selected definition and the observed evidence.

Read [the bundled definition units](documented-definitions.json) for these exact locations.

## Definitions to inspect

- `gdsfactory-0216` — get\_netlist; retained lines 6097–6137.
- `gdsfactory-0037` — plot\_netlist; retained lines 849–885.
- `kqcircuits-0193` — kqcircuits.util.netlist\_extraction; retained lines 11015–11065.
- `palace-0140` — [Mixing lumped and wave ports](#Mixing-lumped-and-wave-ports); retained lines 4064–4069.
- `qtcad-0604` — 2.3.1. Imports and paths; retained lines 34869–34904.

Choose the operation actually defined at these locations, then use the workflow to design its scientific test.

## Context to read

- `palace-0161` — [Controlling inactive ports](#Controlling-inactive-ports).
- `qtcad-0590` — 1.4.1. Imports and paths.
