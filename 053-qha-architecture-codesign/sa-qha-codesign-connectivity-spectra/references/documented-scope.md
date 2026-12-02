# Documented scope

study interaction graphs, frequency allocation and collision/leakage tradeoffs.

Start with the scientific question and the smallest useful result. Select exact definitions from [the source-use record](source-use.json). For a software operation, read its retained signature, parameters, return values and conventions before writing a call. For analysis, write the actual equations and assumptions, then test a known-answer case. Use context sources for interpretation and provenance records for attribution. Keep the result within the selected definition and the observed evidence.

Read [the bundled definition units](documented-definitions.json) for these exact locations.

## Definitions to inspect

- `scqubits-0080` — `ParameterSweep` class; retained lines 2465–2529.
- `qtcad-0338` — A more realistic scenario: noisy electric-dipole spin resonance; retained lines 24213–24266.
- `scqubits-0081` — Creating a ParameterSweep object; retained lines 2530–2603.
- `qtcad-1393` — 3.4. Constructing a valley-coupling map; retained lines 76921–76935.
- `kqcircuits-0030` — kqcircuits.chips.xmons\_direct\_coupling; retained lines 1295–1332.
- `kqcircuits-0153` — kqcircuits.simulations.xmons\_direct\_coupling\_sim; retained lines 9012–9075.

Choose the operation actually defined at these locations, then use the workflow to design its scientific test.

## Context to read

- `qutip-0423` — Underdamped Environment.
