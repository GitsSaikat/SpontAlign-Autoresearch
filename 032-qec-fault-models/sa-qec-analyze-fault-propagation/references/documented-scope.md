# Documented scope

Test whether an extraction schedule or logical gadget handles its declared fault set.

Start with the scientific question and the smallest useful result. Select exact definitions from [the source-use record](source-use.json). For a software operation, read its retained signature, parameters, return values and conventions before writing a call. For analysis, write the actual equations and assumptions, then test a known-answer case. Use context sources for interpretation and provenance records for attribution. Keep the result within the selected definition and the observed evidence.

Read [the bundled definition units](documented-definitions.json) for these exact locations.

## Definitions to inspect

- `stim-api-0402` — stim.PauliString.to_tableau; retained lines 20662–20711.
- `stim-api-0132` — stim.Circuit.shortest_graphlike_error; retained lines 11076–11152.
- `stim-api-0492` — stim.TableauSimulator.postselect_observable; retained lines 24187–24226.
- `sinter-api-0009` — sinter.CompiledSampler.handles_throttling; retained lines 296–312.
- `sinter-api-0012` — sinter.Decoder.compile_decoder_for_dem; retained lines 373–407.
- `sinter-api-0004` — sinter.CollectionOptions; retained lines 154–190.

Choose the operation actually defined at these locations, then use the workflow to design its scientific test.

## Context to read

- `pymatching-0027` — E.
