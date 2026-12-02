# Documented scope

Build and validate repeated syndrome-measurement schedules and detector definitions.

Start with the scientific question and the smallest useful result. Select exact definitions from [the source-use record](source-use.json). For a software operation, read its retained signature, parameters, return values and conventions before writing a call. For analysis, write the actual equations and assumptions, then test a known-answer case. Use context sources for interpretation and provenance records for attribution. Keep the result within the selected definition and the observed evidence.

Read [the bundled definition units](documented-definitions.json) for these exact locations.

## Definitions to inspect

- `stim-api-0113` — stim.Circuit.get_detector_coordinates; retained lines 10063–10103.
- `stim-api-0286` — stim.DetectorErrorModel.num_observables; retained lines 16366–16397.
- `stim-api-0121` — stim.Circuit.num_detectors; retained lines 10588–10614.
- `sinter-api-0001` — sinter.AnonTaskStats; retained lines 86–117.
- `sinter-api-0012` — sinter.Decoder.compile_decoder_for_dem; retained lines 373–407.

Choose the operation actually defined at these locations, then use the workflow to design its scientific test.

## Context to read

- `ldpc-0018` — Received vector decoding.
- `ldpc-0021` — Example: error correction over the binary symmetric channel.
