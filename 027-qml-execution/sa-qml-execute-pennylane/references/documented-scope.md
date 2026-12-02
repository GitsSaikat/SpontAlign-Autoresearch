# Documented scope

Build and run verified PennyLane QNodes for a QML investigation.

Start with the scientific question and the smallest useful result. Select exact definitions from [the source-use record](source-use.json). For a software operation, read its retained signature, parameters, return values and conventions before writing a call. For analysis, write the actual equations and assumptions, then test a known-answer case. Use context sources for interpretation and provenance records for attribution. Keep the result within the selected definition and the observed evidence.

Read [the bundled definition units](documented-definitions.json) for these exact locations.

## Definitions to inspect

- `pennylane-0055` — CODE EXAMPLE: Adjoint with finite shots raises DeviceError; retained lines 1375–1401.
- `pennylane-0128` — DOCUMENTATION: Introduction > Circuits > Parameter Broadcasting in QNodes; retained lines 3277–3318.
- `pennylane-0129` — CODE EXAMPLE: Parameter Broadcasting: Run QNode on Array of Parameters (Python REPL); retained lines 3319–3333.
- `pennylane-0014` — CODE EXAMPLE: Load a default.qubit device with 2 wires; retained lines 313–324.
- `qiskit_aer-0033` — Create a noisy simulator from a device backend; retained lines 864–875.

Choose the operation actually defined at these locations, then use the workflow to design its scientific test.

## Context to read

- `qiskit_aer-0031` — Device Backend Noise Model.
