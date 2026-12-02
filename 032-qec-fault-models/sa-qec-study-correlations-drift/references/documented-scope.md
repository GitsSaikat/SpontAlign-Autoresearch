# Documented scope

Investigate decoder sensitivity to correlations, bias changes, leakage approximations, or calibration drift.

Start with the scientific question and the smallest useful result. Select exact definitions from [the source-use record](source-use.json). For a software operation, read its retained signature, parameters, return values and conventions before writing a call. For analysis, write the actual equations and assumptions, then test a known-answer case. Use context sources for interpretation and provenance records for attribution. Keep the result within the selected definition and the observed evidence.

Read [the bundled definition units](documented-definitions.json) for these exact locations.

## Definitions to inspect

- `stim-0153` — The 'ELSE_CORRELATED_ERROR' Instruction; retained lines 5392–5422.
- `stim-0155` — The 'HERALDED_PAULI_CHANNEL_1' Instruction; retained lines 5492–5560.
- `stim-0154` — The 'HERALDED_ERASE' Instruction; retained lines 5423–5491.
- `ldpc-0036` — BP Decoder; retained lines 1407–1670.

Choose the operation actually defined at these locations, then use the workflow to design its scientific test.

## Context to read

- `ldpc-0020` — Assymetric error channels.
- `ldpc-0002` — Welcome to LDPC’s documentation!.
