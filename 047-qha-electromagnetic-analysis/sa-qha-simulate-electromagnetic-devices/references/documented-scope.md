# Documented scope

build and audit electromagnetic calculations for quantum-device observables.

Start with the scientific question and the smallest useful result. Select exact definitions from [the source-use record](source-use.json). For a software operation, read its retained signature, parameters, return values and conventions before writing a call. For analysis, write the actual equations and assumptions, then test a known-answer case. Use context sources for interpretation and provenance records for attribution. Keep the result within the selected definition and the observed evidence.

Read [the bundled definition units](documented-definitions.json) for these exact locations.

## Definitions to inspect

- `palace-0016` — [Materials](#config-domains-materials); retained lines 336–366.
- `meep-0582` — eigenmode-source; retained lines 27224–27259.
- `meep-0443` — EigenModeSource; retained lines 19789–19950.
- `kqcircuits-0356` — Eigenmode; retained lines 15246–15265.

Choose the operation actually defined at these locations, then use the workflow to design its scientific test.

## Context to read

- `palace-0216` — [Ports and surface currents](#Ports-and-surface-currents).
- `qtcad-0521` — 5.5. Setting up the device and finding the Maxwell eigenmodes.
- `qtcad-0524` — 5.5.3. Creating and running the Maxwell eigenmode solver.
