# Documented scope

identify geometry and packaging mechanisms that create unwanted hardware interactions.

Start with the scientific question and the smallest useful result. Select exact definitions from [the source-use record](source-use.json). For a software operation, read its retained signature, parameters, return values and conventions before writing a call. For analysis, write the actual equations and assumptions, then test a known-answer case. Use context sources for interpretation and provenance records for attribution. Keep the result within the selected definition and the observed evidence.

Read [the bundled definition units](documented-definitions.json) for these exact locations.

## Definitions to inspect

- `palace-0222` — [Eigenmode problems](#Eigenmode-problems); retained lines 6055–6062.
- `kqcircuits-0356` — Eigenmode; retained lines 15246–15265.
- `meep-0582` — eigenmode-source; retained lines 27224–27259.

Choose the operation actually defined at these locations, then use the workflow to design its scientific test.

## Context to read

- `qtcad-0581` — Device package (superconducting circuits).
- `qtcad-0521` — 5.5. Setting up the device and finding the Maxwell eigenmodes.
- `palace-0216` — [Ports and surface currents](#Ports-and-surface-currents).
- `meep-0023` — Linux and BSD Binary Packages.
