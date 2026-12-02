# Documented scope

Simulate QML circuits with Qiskit Aer and inspect exact/noisy/shot execution.

Start with the scientific question and the smallest useful result. Select exact definitions from [the source-use record](source-use.json). For a software operation, read its retained signature, parameters, return values and conventions before writing a call. For analysis, write the actual equations and assumptions, then test a known-answer case. Use context sources for interpretation and provenance records for attribution. Keep the result within the selected definition and the observed evidence.

Read [the bundled definition units](documented-definitions.json) for these exact locations.

## Definitions to inspect

- `qiskit_aer-0008` — Initialize AerSimulator with Matrix Product State Method; retained lines 141–171.
- `qiskit_aer-0013` — Save Statevector and Matrix Product State Data; retained lines 232–258.
- `qiskit_aer-0009` — Density Matrix and Matrix Product State Simulation; retained lines 172–190.
- `qiskit_aer-0035` — Save Final Statevector; retained lines 884–913.
- `mitiq-0102` — Using ZNE to compute the energy landscape of a variational circuit with Qiskit — Mitiq 1.1.0 documentation; retained lines 22448–22919.
- `mitiq-0124` — Digital dynamical decoupling (DDD) with Qiskit on GHZ Circuits — Mitiq 1.1.0 documentation; retained lines 30776–31045.

Choose the operation actually defined at these locations, then use the workflow to design its scientific test.
