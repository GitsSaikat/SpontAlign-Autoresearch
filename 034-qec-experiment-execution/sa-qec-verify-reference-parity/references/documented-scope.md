# Documented scope

Cross-check matrices, circuits, detector models, and decoder outputs against independent tiny references.

Start with the scientific question and the smallest useful result. Select exact definitions from [the source-use record](source-use.json). For a software operation, read its retained signature, parameters, return values and conventions before writing a call. For analysis, write the actual equations and assumptions, then test a known-answer case. Use context sources for interpretation and provenance records for attribution. Keep the result within the selected definition and the observed evidence.

Read [the bundled definition units](documented-definitions.json) for these exact locations.

## Definitions to inspect

- `stim-api-0108` — stim.Circuit.explain_detector_error_model_errors; retained lines 9744–9806.
- `ldpc-0032` — Mod2 Linear Algebra; retained lines 932–1269.
- `stim-api-0106` — stim.Circuit.detector_error_model; retained lines 9506–9607.
- `sinter-api-0013` — sinter.Decoder.decode_via_files; retained lines 408–460.
- `sinter-api-0021` — sinter.Task.strong_id_bytes; retained lines 697–722.

Choose the operation actually defined at these locations, then use the workflow to design its scientific test.

## Context to read

- `stim-0214` — doc/result_formats.md.
- `pymatching-0006` — Decoding Stim circuits.
