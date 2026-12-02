# Documented scope

Implement and diagnose PyMatching decoding under its model assumptions.

Start with the scientific question and the smallest useful result. Select exact definitions from [the source-use record](source-use.json). For a software operation, read its retained signature, parameters, return values and conventions before writing a call. For analysis, write the actual equations and assumptions, then test a known-answer case. Use context sources for interpretation and provenance records for attribution. Keep the result within the selected definition and the observed evidence.

Read [the bundled definition units](documented-definitions.json) for these exact locations.

## Definitions to inspect

- `pymatching-0017` — Matching; retained lines 766–2017.
- `stim-0198` — 6. Use `pymatching` to correct errors in a circuit; retained lines 7433–7532.
- `pymatching-0002` — PyMatching 2; retained lines 19–49.
- `stim-api-0405` — stim.PauliStringIterator; retained lines 20769–20793.
- `sinter-api-0021` — sinter.Task.strong_id_bytes; retained lines 697–722.
- `sinter-api-0025` — sinter.TaskStats.to_anon_stats; retained lines 826–851.

Choose the operation actually defined at these locations, then use the workflow to design its scientific test.

## Context to read

- `pymatching-0040` — Search — PyMatching 2.1.0 documentation.
