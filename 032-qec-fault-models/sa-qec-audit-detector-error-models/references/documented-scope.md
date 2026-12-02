# Documented scope

Check that a detector error model preserves the relevant circuit fault information.

Start with the scientific question and the smallest useful result. Select exact definitions from [the source-use record](source-use.json). For a software operation, read its retained signature, parameters, return values and conventions before writing a call. For analysis, write the actual equations and assumptions, then test a known-answer case. Use context sources for interpretation and provenance records for attribution. Keep the result within the selected definition and the observed evidence.

Read [the bundled definition units](documented-definitions.json) for these exact locations.

## Definitions to inspect

- `stim-api-0106` — stim.Circuit.detector_error_model; retained lines 9506–9607.
- `stim-api-0253` — stim.DemTarget.is_separator; retained lines 15234–15257.
- `sinter-api-0021` — sinter.Task.strong_id_bytes; retained lines 697–722.
- `sinter-api-0022` — sinter.Task.strong_id_text; retained lines 723–749.
- `sinter-api-0023` — sinter.Task.strong_id_value; retained lines 750–777.

Choose the operation actually defined at these locations, then use the workflow to design its scientific test.

## Context to read

- `stim-0075` — separator target.
- `pymatching-0006` — Decoding Stim circuits.
