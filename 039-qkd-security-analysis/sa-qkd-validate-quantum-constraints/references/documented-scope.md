# Documented scope

check mathematical validity of states, measurements, covariance matrices, and optimization constraints.

Start with the scientific question and the smallest useful result. Select exact definitions from [the source-use record](source-use.json). For a software operation, read its retained signature, parameters, return values and conventions before writing a call. For analysis, write the actual equations and assumptions, then test a known-answer case. Use context sources for interpretation and provenance records for attribution. Keep the result within the selected definition and the observed evidence.

Read [the bundled definition units](documented-definitions.json) for these exact locations.

## Definitions to inspect

- `openqkdsecurity-0024` — 3.2.8 Math Solver Modules; retained lines 1419–1544.
- `qosst-1420` — Simulator.covariance(self) -> Tuple[float, float, float]; retained lines 25659–25691.
- `sequence-0531` — class QuantumManagerDensityFock; retained lines 9594–9602.
- `sequence-0522` — QuantumManagerDensity.new(self, state: OneDimensionInput | TwoDimensionInput=((1 + 0j, 0j), (0j, 0j))) -> int; retained lines 9464–9474.
- `openqkdsecurity-0021` — 3.2.5 Description Modules; retained lines 1131–1175.
- `openqkdsecurity-0008` — 2.1 Basic Layout; retained lines 183–334.

Choose the operation actually defined at these locations, then use the workflow to design its scientific test.

## Context to read

- `sequence-0528` — QuantumManagerDensity.reorder_qubits_ascending_keys(self, state: DensityState) -> None.
