# Documented scope

Validate exploratory QML findings on fresh conditions with uncertainty and failure reporting.

Start with the scientific question and the smallest useful result. Select exact definitions from [the source-use record](source-use.json). For a software operation, read its retained signature, parameters, return values and conventions before writing a call. For analysis, write the actual equations and assumptions, then test a known-answer case. Use context sources for interpretation and provenance records for attribution. Keep the result within the selected definition and the observed evidence.

Read [the bundled definition units](documented-definitions.json) for these exact locations.

## Definitions to inspect

- `mitiq-0092` — Breaking into error mitigation with Mitiq’s calibration module — Mitiq 1.1.0 documentation; retained lines 19773–20065.
- `mitiq-0024` — Resource Requirements — Mitiq 1.1.0 documentation; retained lines 10994–11107.
- `mitiq-0022` — Calibration — Mitiq 1.1.0 documentation; retained lines 10526–10682.
- `mitiq-0115` — ZNE on Stim backend with Cirq: Logical randomized benchmarking circuits — Mitiq 1.1.0 documentation; retained lines 27594–27862.
- `pennylane-0047` — CODE EXAMPLE: Shot batching with qp.set_shots; retained lines 1154–1170.
- `pennylane-0044` — DOCUMENTATION: Creating a quantum node > Shots; retained lines 1097–1122.

Choose the operation actually defined at these locations, then use the workflow to design its scientific test.
