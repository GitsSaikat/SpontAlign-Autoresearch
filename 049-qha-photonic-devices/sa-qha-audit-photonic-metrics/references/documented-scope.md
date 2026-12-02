# Documented scope

verify optical and quantum performance claims with consistent normalization and conditioning.

Start with the scientific question and the smallest useful result. Select exact definitions from [the source-use record](source-use.json). For a software operation, read its retained signature, parameters, return values and conventions before writing a call. For analysis, write the actual equations and assumptions, then test a known-answer case. Use context sources for interpretation and provenance records for attribution. Keep the result within the selected definition and the observed evidence.

Read [the bundled definition units](documented-definitions.json) for these exact locations.

## Definitions to inspect

- `scqubits-0435` — scqubits.Fluxonium.t1\_inductive; retained lines 34719–34747.
- `scqubits-0431` — scqubits.Fluxonium.t1\_capacitive; retained lines 34575–34604.
- `meep-0594` — Flux Spectra; retained lines 27514–27561.

Choose the operation actually defined at these locations, then use the workflow to design its scientific test.

## Context to read

- `meep-0322` — When computing the reflection coefficient |S11|2, is it necessary to perform a separate normalization run to obtain the incident fields?.
- `qutip-0443` — Steadystate correlation function.
- `pyepr-0192` — Tutorial 5: Generic Junction Potential and Fluxonium EPR.
- `kqcircuits-0052` — kqcircuits.elements.fluxlines.
