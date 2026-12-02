# Documented scope

Design a neural or learned decoder without oracle leakage or unfair baseline comparisons.

Start with the scientific question and the smallest useful result. Select exact definitions from [the source-use record](source-use.json). For a software operation, read its retained signature, parameters, return values and conventions before writing a call. For analysis, write the actual equations and assumptions, then test a known-answer case. Use context sources for interpretation and provenance records for attribution. Keep the result within the selected definition and the observed evidence.

Read [the bundled definition units](documented-definitions.json) for these exact locations.

## Definitions to inspect

- `ldpc-0048` — Sinter Decoders; retained lines 2718–2799.
- `sinter-api-0017` — sinter.Sampler.compiled_sampler_for_task; retained lines 533–546.
- `sinter-api-0027` — sinter.TaskStats.with_edits; retained lines 879–897.
- `sinter-api-0021` — sinter.Task.strong_id_bytes; retained lines 697–722.
- `pymatching-0013` — Noisy syndromes; retained lines 591–683.
- `stim-api-0112` — stim.Circuit.generated; retained lines 9957–10062.

Choose the operation actually defined at these locations, then use the workflow to design its scientific test.

## Context to read

- `ldpc-0019` — Syndrome decoding.
