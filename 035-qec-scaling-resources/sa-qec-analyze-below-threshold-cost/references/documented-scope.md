# Documented scope

Estimate resource requirements for a target logical reliability without unsupported extrapolation.

Start with the scientific question and the smallest useful result. Select exact definitions from [the source-use record](source-use.json). For a software operation, read its retained signature, parameters, return values and conventions before writing a call. For analysis, write the actual equations and assumptions, then test a known-answer case. Use context sources for interpretation and provenance records for attribution. Keep the result within the selected definition and the observed evidence.

Read [the bundled definition units](documented-definitions.json) for these exact locations.

## Definitions to inspect

- `sinter-api-0047` — sinter.shot_error_rate_to_piece_error_rate; retained lines 1947–2014.
- `stim-api-0130` — stim.Circuit.search_for_undetectable_logical_errors; retained lines 10902–11001.
- `stim-api-0310` — stim.FlipSimulator.num_qubits; retained lines 17528–17552.
- `stim-api-0251` — stim.DemTarget.is_logical_observable_id; retained lines 15186–15209.
- `sinter-api-0018` — sinter.Task; retained lines 547–600.
- `sinter-api-0040` — sinter.plot_error_rate; retained lines 1602–1673.

Choose the operation actually defined at these locations, then use the workflow to design its scientific test.

## Context to read

- `ldpc-0012` — Code dimension (number of logical bits).
