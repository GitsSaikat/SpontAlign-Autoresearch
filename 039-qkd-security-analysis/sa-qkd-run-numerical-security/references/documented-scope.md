# Documented scope

evaluate a protocol with OpenQKDsecurity while preserving bound direction and feasibility.

Start with the scientific question and the smallest useful result. Select exact definitions from [the source-use record](source-use.json). For a software operation, read its retained signature, parameters, return values and conventions before writing a call. For analysis, write the actual equations and assumptions, then test a known-answer case. Use context sources for interpretation and provenance records for attribution. Keep the result within the selected definition and the observed evidence.

Read [the bundled definition units](documented-definitions.json) for these exact locations.

## Definitions to inspect

- `openqkdsecurity-0021` — 3.2.5 Description Modules; retained lines 1131–1175.
- `openqkdsecurity-0010` — 2.2.1 MainIteration; retained lines 338–358.
- `openqkdsecurity-0024` — 3.2.8 Math Solver Modules; retained lines 1419–1544.
- `sequence-0640` — class DBDPayload; retained lines 11351–11359.

Choose the operation actually defined at these locations, then use the workflow to design its scientific test.

## Context to read

- `sequence-0698` — Function Descriptions.
- `qosst-0326` — UNKNOWN_COMMAND.
- `tno_qkd_key_rate-0136` — Detector.customise(self, name: str | None=None, jitter_source: float | None=None, jitter_detector: float | None=None, dead_time: float | None=None, detection_window: float | None=None, efficiency_system: float | None=None, polarization_drift: float | None=None, error_detector: float | None=None, dark_count_frequency: float | None=None, dark_count_rate: float | None=None, detection_frequency: float | None=None, interval: float | None=None, efficiency_detector: float | None=None, efficiency_party: float | None=None) -> Detector.
