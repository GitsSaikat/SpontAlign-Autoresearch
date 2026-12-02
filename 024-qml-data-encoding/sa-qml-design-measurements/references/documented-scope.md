# Documented scope

Choose valid readouts and estimate measurement cost for a QML task.

Start with the scientific question and the smallest useful result. Select exact definitions from [the source-use record](source-use.json). For a software operation, read its retained signature, parameters, return values and conventions before writing a call. For analysis, write the actual equations and assumptions, then test a known-answer case. Use context sources for interpretation and provenance records for attribution. Keep the result within the selected definition and the observed evidence.

Read [the bundled definition units](documented-definitions.json) for these exact locations.

## Definitions to inspect

- `mitiq-0121` — Classical Shadows Protocol with Cirq — Mitiq 1.1.0 documentation; retained lines 29508–29862.
- `pennylane-0041` — DOCUMENTATION: Measurements > Combined measurements; retained lines 1014–1042.
- `mitiq-0021` — Observables — Mitiq 1.1.0 documentation; retained lines 10334–10525.
- `pennylane-0127` — CODE EXAMPLE: Create a QuantumTape and inspect operations and measurements; retained lines 3256–3276.
- `pennylane-0113` — DOCUMENTATION: Dynamic quantum circuits > Collecting statistics on mid-circuit measurements; retained lines 2879–2912.

Choose the operation actually defined at these locations, then use the workflow to design its scientific test.

## Context to read

- `pennylane-0040` — DOCUMENTATION: Measurements.
