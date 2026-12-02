# Documented scope

Connect a quantum circuit layer to a classical learning pipeline.

Start with the scientific question and the smallest useful result. Select exact definitions from [the source-use record](source-use.json). For a software operation, read its retained signature, parameters, return values and conventions before writing a call. For analysis, write the actual equations and assumptions, then test a known-answer case. Use context sources for interpretation and provenance records for attribution. Keep the result within the selected definition and the observed evidence.

Read [the bundled definition units](documented-definitions.json) for these exact locations.

## Definitions to inspect

- `pennylane-0017` — CODE EXAMPLE: Declare a QNode with the torch interface; retained lines 378–391.
- `pennylane-0066` — CODE EXAMPLE: JAXopt GradientDescent optimization of a jitted QNode; retained lines 1701–1730.
- `pennylane-0072` — CODE EXAMPLE: Optax Adam optimization of a QNode; retained lines 1866–1901.

Choose the operation actually defined at these locations, then use the workflow to design its scientific test.

## Context to read

- `pennylane-0059` — DOCUMENTATION: PyTorch interface.
- `mitiq-0009` — Changelog — Mitiq 1.1.0 documentation.
