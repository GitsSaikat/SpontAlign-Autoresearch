# Documented scope

evaluate architecture choices under matched physical tasks and resource constraints.

Start with the scientific question and the smallest useful result. Select exact definitions from [the source-use record](source-use.json). For a software operation, read its retained signature, parameters, return values and conventions before writing a call. For analysis, write the actual equations and assumptions, then test a known-answer case. Use context sources for interpretation and provenance records for attribution. Keep the result within the selected definition and the observed evidence.

Read [the bundled definition units](documented-definitions.json) for these exact locations.

## Definitions to inspect

- `kqcircuits-0030` — kqcircuits.chips.xmons\_direct\_coupling; retained lines 1295–1332.
- `scqubits-0206` — Charge-coupled impedance noise; retained lines 19336–19380.
- `pyepr-0210` — 2 — Transmon coupled to a readout resonator; retained lines 11605–11662.
- `kqcircuits-0152` — kqcircuits.simulations.xmons\_direct\_coupling\_full\_chip\_sim; retained lines 8938–9005.
- `scqubits-0212` — Basic coherence time calculations: noise channels; retained lines 19547–19664.
- `qtcad-1393` — 3.4. Constructing a valley-coupling map; retained lines 76921–76935.
- `qtcad-0409` — Spin–orbit coupling; retained lines 27182–27200.

Choose the operation actually defined at these locations, then use the workflow to design its scientific test.
