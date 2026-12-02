# Documented scope

Define a prospective, resource-aware protocol for a QML experiment or replication.

Start with the scientific question and the smallest useful result. Select exact definitions from [the source-use record](source-use.json). For a software operation, read its retained signature, parameters, return values and conventions before writing a call. For analysis, write the actual equations and assumptions, then test a known-answer case. Use context sources for interpretation and provenance records for attribution. Keep the result within the selected definition and the observed evidence.

Read [the bundled definition units](documented-definitions.json) for these exact locations.

## Definitions to inspect

- `pennylane-0055` — CODE EXAMPLE: Adjoint with finite shots raises DeviceError; retained lines 1375–1401.
- `mitiq-0024` — Resource Requirements — Mitiq 1.1.0 documentation; retained lines 10994–11107.
- `pennylane-0057` — CODE EXAMPLE: Adjoint differentiation with expectation value; retained lines 1427–1453.
- `pennylane-0066` — CODE EXAMPLE: JAXopt GradientDescent optimization of a jitted QNode; retained lines 1701–1730.
- `pennylane-0053` — DOCUMENTATION: Unsupported gradient configurations > Adjoint differentiation; retained lines 1288–1358.
- `mitiq-0020` — Executors — Mitiq 1.1.0 documentation; retained lines 9908–10333.

Choose the operation actually defined at these locations, then use the workflow to design its scientific test.
