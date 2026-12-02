# Documented scope

connect optical components to emitter, detector, and quantum-state dynamics.

Start with the scientific question and the smallest useful result. Select exact definitions from [the source-use record](source-use.json). For a software operation, read its retained signature, parameters, return values and conventions before writing a call. For analysis, write the actual equations and assumptions, then test a known-answer case. Use context sources for interpretation and provenance records for attribution. Keep the result within the selected definition and the observed evidence.

Read [the bundled definition units](documented-definitions.json) for these exact locations.

## Definitions to inspect

- `qutip-0367` — The Floquet-Markov master equation in QuTiP; retained lines 23667–23765.
- `qutip-0348` — Bloch-Redfield master equation in QuTiP; retained lines 22714–22843.
- `gdsfactory-1289` — ge\_detector\_straight\_si\_contacts; retained lines 17749–17795.
- `meep-0169` — Does Meep support photonics inverse design?; retained lines 2363–2367.

Choose the operation actually defined at these locations, then use the workflow to design its scientific test.

## Context to read

- `scqubits-0228` — `photon_number`.
- `gdsfactory-0004` — Photonics.
- `scqubits-0334` — scqubits.io\_utils.fileio\_qutip.
