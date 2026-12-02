# Documented scope

Implement stabilizer-circuit sampling while preserving detector and logical semantics.

Start with the scientific question and the smallest useful result. Select exact definitions from [the source-use record](source-use.json). For a software operation, read its retained signature, parameters, return values and conventions before writing a call. For analysis, write the actual equations and assumptions, then test a known-answer case. Use context sources for interpretation and provenance records for attribution. Keep the result within the selected definition and the observed evidence.

Read [the bundled definition units](documented-definitions.json) for these exact locations.

## Definitions to inspect

- `stim-api-0214` — stim.CompiledDetectorSampler.sample; retained lines 14044–14183.
- `stim-api-0099` — stim.Circuit.compile_detector_sampler; retained lines 8991–9042.
- `stim-api-0129` — stim.Circuit.reference_sample; retained lines 10863–10901.
- `sinter-api-0008` — sinter.CompiledSampler; retained lines 286–295.
- `sinter-api-0017` — sinter.Sampler.compiled_sampler_for_task; retained lines 533–546.
- `sinter-api-0009` — sinter.CompiledSampler.handles_throttling; retained lines 296–312.
- `pymatching-0017` — Matching; retained lines 766–2017.

Choose the operation actually defined at these locations, then use the workflow to design its scientific test.
