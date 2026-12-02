# Documented scope

Establish what prior QEC results actually assume and where a new study could be informative.

Start with the scientific question and the smallest useful result. Select exact definitions from [the source-use record](source-use.json). For a software operation, read its retained signature, parameters, return values and conventions before writing a call. For analysis, write the actual equations and assumptions, then test a known-answer case. Use context sources for interpretation and provenance records for attribution. Keep the result within the selected definition and the observed evidence.

Read [the bundled definition units](documented-definitions.json) for these exact locations.

## Definitions to inspect

- `stim-api-0106` — stim.Circuit.detector_error_model; retained lines 9506–9607.
- `stim-api-0211` — stim.CompiledDetectorSampler; retained lines 13964–13973.
- `stim-api-0213` — stim.CompiledDetectorSampler.__repr__; retained lines 14032–14043.
- `sinter-0013` — How it works; retained lines 2588–2609.

Choose the operation actually defined at these locations, then use the workflow to design its scientific test.

## Context to read

- `sinter-0011` — glue/sample/README.md.
- `ldpc-0002` — Welcome to LDPC’s documentation!.
- `sinter-0022` — The csv format for sample statistics.
