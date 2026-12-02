# Documented scope

compose photonic components into layout and circuit models with consistent interfaces.

Start with the scientific question and the smallest useful result. Select exact definitions from [the source-use record](source-use.json). For a software operation, read its retained signature, parameters, return values and conventions before writing a call. For analysis, write the actual equations and assumptions, then test a known-answer case. Use context sources for interpretation and provenance records for attribution. Keep the result within the selected definition and the observed evidence.

Read [the bundled definition units](documented-definitions.json) for these exact locations.

## Definitions to inspect

- `gdsfactory-1312` — edge\_coupler\_silicon; retained lines 18922–18960.
- `meep-0321` — S-Parameters of a Directional Coupler; retained lines 9427–9672.
- `gdsfactory-1314` — edge\_coupler\_silicon; retained lines 19001–19039.
- `palace-0140` — [Mixing lumped and wave ports](#Mixing-lumped-and-wave-ports); retained lines 4064–4069.
- `palace-0263` — [Scattering Parameters](#Scattering-Parameters); retained lines 7537–7555.
- `kqcircuits-0038` — kqcircuits.elements.capacitive\_x\_coupler; retained lines 1553–1595.

Choose the operation actually defined at these locations, then use the workflow to design its scientific test.

## Context to read

- `meep-0168` — Can Meep model Raman scattering?.
