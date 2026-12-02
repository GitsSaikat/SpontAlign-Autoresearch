# Documented scope

Test why a QEC construction, schedule, or decoder changes performance.

Start with the scientific question and the smallest useful result. Select exact definitions from [the source-use record](source-use.json). For a software operation, read its retained signature, parameters, return values and conventions before writing a call. For analysis, write the actual equations and assumptions, then test a known-answer case. Use context sources for interpretation and provenance records for attribution. Keep the result within the selected definition and the observed evidence.

Read [the bundled definition units](documented-definitions.json) for these exact locations.

## Definitions to inspect

- `stim-api-0106` — stim.Circuit.detector_error_model; retained lines 9506–9607.
- `sinter-api-0006` — sinter.CompiledDecoder; retained lines 226–242.
- `sinter-api-0011` — sinter.Decoder; retained lines 353–372.
- `stim-api-0251` — stim.DemTarget.is_logical_observable_id; retained lines 15186–15209.
- `stim-api-0533` — stim.target_logical_observable_id; retained lines 25699–25727.
- `sinter-api-0012` — sinter.Decoder.compile_decoder_for_dem; retained lines 373–407.

Choose the operation actually defined at these locations, then use the workflow to design its scientific test.

## Context to read

- `ldpc-0012` — Code dimension (number of logical bits).
