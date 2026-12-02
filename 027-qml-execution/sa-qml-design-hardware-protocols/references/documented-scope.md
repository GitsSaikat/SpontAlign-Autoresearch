# Documented scope

prepare a processor-agnostic hardware experiment protocol using documented circuit and noise models.

Start with the scientific question and the smallest useful result. Select exact definitions from [the source-use record](source-use.json). For a software operation, read its retained signature, parameters, return values and conventions before writing a call. For analysis, write the actual equations and assumptions, then test a known-answer case. Use context sources for interpretation and provenance records for attribution. Keep the result within the selected definition and the observed evidence.

Read [the bundled definition units](documented-definitions.json) for these exact locations.

## Definitions to inspect

- `mitiq-0022` — Calibration — Mitiq 1.1.0 documentation; retained lines 10526–10682.
- `mitiq-0104` — ZNE with Qiskit: Layerwise folding — Mitiq 1.1.0 documentation; retained lines 23144–23494.
- `mitiq-0097` — Error mitigation with Cirq on IBMQ backends — Mitiq 1.1.0 documentation; retained lines 21095–21375.
- `mitiq-0019` — Frontends and Backends — Mitiq 1.1.0 documentation; retained lines 9816–9907.
- `qiskit_aer-0033` — Create a noisy simulator from a device backend; retained lines 864–875.

Choose the operation actually defined at these locations, then use the workflow to design its scientific test.

## Context to read

- `qiskit_aer-0031` — Device Backend Noise Model.
