# Documented scope

translate device evidence into justified noise and resource inputs for architecture or QEC analysis.

Start with the scientific question and the smallest useful result. Select exact definitions from [the source-use record](source-use.json). For a software operation, read its retained signature, parameters, return values and conventions before writing a call. For analysis, write the actual equations and assumptions, then test a known-answer case. Use context sources for interpretation and provenance records for attribution. Keep the result within the selected definition and the observed evidence.

Read [the bundled definition units](documented-definitions.json) for these exact locations.

## Definitions to inspect

- `scqubits-0207` — Flux-bias line noise; retained lines 19381–19424.
- `qutip-0004` — API documentation; retained lines 503–936.
- `scqubits-0204` — Capacitive noise; retained lines 19243–19287.
- `qtcad-0240` — 8.4. Simulation without noise; retained lines 19180–19228.
- `qutip-0346` — Introduction; retained lines 22581–22597.

Choose the operation actually defined at these locations, then use the workflow to design its scientific test.

## Context to read

- `qtcad-0229` — 5.4.2. Atomic structure relaxation.
- `meep-0111` — How do I model incoherent spontaneous/thermal emission?.
