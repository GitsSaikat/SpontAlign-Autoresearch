# Documented scope

Assess sampling error and allocate measurement repetitions in QML.

Start with the scientific question and the smallest useful result. Select exact definitions from [the source-use record](source-use.json). For a software operation, read its retained signature, parameters, return values and conventions before writing a call. For analysis, write the actual equations and assumptions, then test a known-answer case. Use context sources for interpretation and provenance records for attribution. Keep the result within the selected definition and the observed evidence.

Read [the bundled definition units](documented-definitions.json) for these exact locations.

## Definitions to inspect

- `mitiq-0020` — Executors — Mitiq 1.1.0 documentation; retained lines 9908–10333.
- `pennylane-0044` — DOCUMENTATION: Creating a quantum node > Shots; retained lines 1097–1122.
- `qiskit_aer-0022` — Simulate a GHZ state circuit with SamplerV2; retained lines 627–655.
- `pennylane-0047` — CODE EXAMPLE: Shot batching with qp.set_shots; retained lines 1154–1170.
- `pennylane-0055` — CODE EXAMPLE: Adjoint with finite shots raises DeviceError; retained lines 1375–1401.

Choose the operation actually defined at these locations, then use the workflow to design its scientific test.

## Context to read

- `pennylane-0045` — DOCUMENTATION: Return Types Specification > Shot vectors.
