# Documented scope

Prepare leakage-safe classical data for a quantum/classical learning comparison.

Start with the scientific question and the smallest useful result. Select exact definitions from [the source-use record](source-use.json). For a software operation, read its retained signature, parameters, return values and conventions before writing a call. For analysis, write the actual equations and assumptions, then test a known-answer case. Use context sources for interpretation and provenance records for attribution. Keep the result within the selected definition and the observed evidence.

Read [the bundled definition units](documented-definitions.json) for these exact locations.

## Definitions to inspect

- `pennylane-0032` — DOCUMENTATION: Release 0.20.0; retained lines 788–799.
- `pennylane-0026` — CODE EXAMPLE: Merge Amplitude Embedding Transform Example; retained lines 645–674.
- `pennylane-0033` — CODE EXAMPLE: Quantum kernel circuit and kernel matrices using qml.kernels; retained lines 800–831.

Choose the operation actually defined at these locations, then use the workflow to design its scientific test.

## Context to read

- `pennylane-0082` — DOCUMENTATION: qp.kernels > Overview.
