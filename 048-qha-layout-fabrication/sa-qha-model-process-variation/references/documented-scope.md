# Documented scope

predict process-sensitive device behavior and distinguish robustness from nominal optimization.

Start with the scientific question and the smallest useful result. Select exact definitions from [the source-use record](source-use.json). For a software operation, read its retained signature, parameters, return values and conventions before writing a call. For analysis, write the actual equations and assumptions, then test a known-answer case. Use context sources for interpretation and provenance records for attribution. Keep the result within the selected definition and the observed evidence.

Read [the bundled definition units](documented-definitions.json) for these exact locations.

## Definitions to inspect

- `pyepr-0158` — Tutorial 3: Circuit QED Parameters — Josephson Junctions, Transmons, and Unit Conversions; retained lines 10481–10494.
- `pyepr-0176` — Summary: Connecting Circuit Parameters to the EPR Workflow; retained lines 10764–10793.
- `qtcad-0575` — 3.5.1. Preamble, file paths, and base simulation parameters; retained lines 33804–33857.
- `sqcircuit-0009` — Junction; retained lines 607–657.
- `scqubits-0163` — Branch types and parameters:; retained lines 17912–17919.
- `palace-0178` — [Tuning parameters](#Tuning-parameters); retained lines 5208–5218.

Choose the operation actually defined at these locations, then use the workflow to design its scientific test.

## Context to read

- `qtcad-0606` — 2.4. Extracting geometry parameters from a layout file.
