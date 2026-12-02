# Documented scope

connect resonator or device dynamics to readout observables and backaction.

Start with the scientific question and the smallest useful result. Select exact definitions from [the source-use record](source-use.json). For a software operation, read its retained signature, parameters, return values and conventions before writing a call. For analysis, write the actual equations and assumptions, then test a known-answer case. Use context sources for interpretation and provenance records for attribution. Keep the result within the selected definition and the observed evidence.

Read [the bundled definition units](documented-definitions.json) for these exact locations.

## Definitions to inspect

- `pyepr-0210` — 2 — Transmon coupled to a readout resonator; retained lines 11605–11662.
- `qutip-0465` — Obtaining measurement statistics(Projective); retained lines 28552–28620.
- `kqcircuits-0054` — kqcircuits.elements.hanger\_resonator; retained lines 2318–2358.

Choose the operation actually defined at these locations, then use the workflow to design its scientific test.

## Context to read

- `qutip-0463` — Performing a basic measurement (Projective).
- `palace-0165` — [Single transmon with read-out resonator from [`DeviceLayout.jl`](https://aws-cqc.github.io/DeviceLayout.jl/)](#Single-transmon-with-read-out-resonator-from-[DeviceLayout.jl](https://aws-cqc.github.io/DeviceLayout.jl/)).
- `scqubits-0047` — Example 1: fluxonium coupled to resonator.
- `scqubits-0051` — Example 2: two transmons coupled to a resonator.
