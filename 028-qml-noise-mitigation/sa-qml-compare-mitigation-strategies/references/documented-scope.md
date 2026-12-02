# Documented scope

Select and evaluate readout mitigation, CDR, twirling, or combined mitigation without selection leakage.

Start with the scientific question and the smallest useful result. Select exact definitions from [the source-use record](source-use.json). For a software operation, read its retained signature, parameters, return values and conventions before writing a call. For analysis, write the actual equations and assumptions, then test a known-answer case. Use context sources for interpretation and provenance records for attribution. Keep the result within the selected definition and the observed evidence.

Read [the bundled definition units](documented-definitions.json) for these exact locations.

## Definitions to inspect

- `mitiq-0024` — Resource Requirements — Mitiq 1.1.0 documentation; retained lines 10994–11107.
- `pennylane-0127` — CODE EXAMPLE: Create a QuantumTape and inspect operations and measurements; retained lines 3256–3276.
- `pennylane-0056` — CODE EXAMPLE: Adjoint with device_vjp for probs measurement; retained lines 1402–1426.

Choose the operation actually defined at these locations, then use the workflow to design its scientific test.

## Context to read

- `mitiq-0005` — Users Guide — Mitiq 1.1.0 documentation.
- `mitiq-0071` — Pauli Twirling — Mitiq 1.1.0 documentation.
- `mitiq-0041` — What happens when I use CDR? — Mitiq 1.1.0 documentation.
