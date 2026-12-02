# Documented scope

Coordinate an autonomous, evidence-driven QML investigation from a broad question or existing results.

Start with the scientific question and the smallest useful result. Select exact definitions from [the source-use record](source-use.json). For a software operation, read its retained signature, parameters, return values and conventions before writing a call. For analysis, write the actual equations and assumptions, then test a known-answer case. Use context sources for interpretation and provenance records for attribution. Keep the result within the selected definition and the observed evidence.

Read [the bundled definition units](documented-definitions.json) for these exact locations.

## Definitions to inspect

- `pennylane-0033` — CODE EXAMPLE: Quantum kernel circuit and kernel matrices using qml.kernels; retained lines 800–831.
- `pennylane-0017` — CODE EXAMPLE: Declare a QNode with the torch interface; retained lines 378–391.
- `pennylane-0129` — CODE EXAMPLE: Parameter Broadcasting: Run QNode on Array of Parameters (Python REPL); retained lines 3319–3333.
- `mitiq-0024` — Resource Requirements — Mitiq 1.1.0 documentation; retained lines 10994–11107.

Choose the operation actually defined at these locations, then use the workflow to design its scientific test.

## Context to read

- `mitiq-0018` — Core Concepts — Mitiq 1.1.0 documentation.
- `pennylane-0082` — DOCUMENTATION: qp.kernels > Overview.
