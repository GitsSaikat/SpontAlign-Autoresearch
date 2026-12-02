# Documented scope

Search code or schedule candidates under constrained, falsifiable objectives.

Start with the scientific question and the smallest useful result. Select exact definitions from [the source-use record](source-use.json). For a software operation, read its retained signature, parameters, return values and conventions before writing a call. For analysis, write the actual equations and assumptions, then test a known-answer case. Use context sources for interpretation and provenance records for attribution. Keep the result within the selected definition and the observed evidence.

Read [the bundled definition units](documented-definitions.json) for these exact locations.

## Definitions to inspect

- `stim-api-0418` — stim.Tableau.__repr__; retained lines 21103–21114.
- `sinter-api-0006` — sinter.CompiledDecoder; retained lines 226–242.
- `stim-api-0457` — stim.TableauIterator.__next__; retained lines 22927–22938.
- `stim-api-0411` — stim.Tableau.__eq__; retained lines 20932–20944.
- `sinter-api-0011` — sinter.Decoder; retained lines 353–372.
- `sinter-api-0012` — sinter.Decoder.compile_decoder_for_dem; retained lines 373–407.

Choose the operation actually defined at these locations, then use the workflow to design its scientific test.

## Context to read

- `ldpc-0012` — Code dimension (number of logical bits).
