# Documented scope

Build explanatory understanding from QEC results and select the next informative investigation.

Start with the scientific question and the smallest useful result. Select exact definitions from [the source-use record](source-use.json). For a software operation, read its retained signature, parameters, return values and conventions before writing a call. For analysis, write the actual equations and assumptions, then test a known-answer case. Use context sources for interpretation and provenance records for attribution. Keep the result within the selected definition and the observed evidence.

Read [the bundled definition units](documented-definitions.json) for these exact locations.

## Definitions to inspect

- `sinter-api-0027` — sinter.TaskStats.with_edits; retained lines 879–897.
- `stim-api-0251` — stim.DemTarget.is_logical_observable_id; retained lines 15186–15209.
- `stim-api-0106` — stim.Circuit.detector_error_model; retained lines 9506–9607.
- `sinter-api-0025` — sinter.TaskStats.to_anon_stats; retained lines 826–851.
- `sinter-api-0026` — sinter.TaskStats.to_csv_line; retained lines 852–878.

Choose the operation actually defined at these locations, then use the workflow to design its scientific test.

## Context to read

- `stim-0067` — logical_observable instruction.
- `ldpc-0012` — Code dimension (number of logical bits).
