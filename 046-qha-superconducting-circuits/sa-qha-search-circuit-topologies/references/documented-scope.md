# Documented scope

explore circuit topologies under physical, numerical, and fabrication constraints.

Start with the scientific question and the smallest useful result. Select exact definitions from [the source-use record](source-use.json). For a software operation, read its retained signature, parameters, return values and conventions before writing a call. For analysis, write the actual equations and assumptions, then test a known-answer case. Use context sources for interpretation and provenance records for attribution. Keep the result within the selected definition and the observed evidence.

Read [the bundled definition units](documented-definitions.json) for these exact locations.

## Definitions to inspect

- `sqcircuit-0006` — Circuit; retained lines 95–497.
- `scqubits-0158` — Calculating and plotting the “effective” noise effects; retained lines 17754–17811.
- `meep-0243` — Optimization Studies of Parallel Simulations; retained lines 3773–3780.
- `kqcircuits-0066` — kqcircuits.elements.smooth\_capacitor; retained lines 2908–2975.
- `palace-0192` — [Running the Transmon Model with Circuit Synthesis](#Running-the-Transmon-Model-with-Circuit-Synthesis); retained lines 5511–5630.
- `kqcircuits-0382` — kqcircuits.simulations.export.elmer.elmer\_solution; retained lines 16449–16720.

Choose the operation actually defined at these locations, then use the workflow to design its scientific test.

## Context to read

- `scqubits-0299` — scqubits.core.circuit\_noise.
