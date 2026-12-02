# Documented scope

Explain why syndrome-consistent corrections can produce different logical outcomes.

Start with the scientific question and the smallest useful result. Select exact definitions from [the source-use record](source-use.json). For a software operation, read its retained signature, parameters, return values and conventions before writing a call. For analysis, write the actual equations and assumptions, then test a known-answer case. Use context sources for interpretation and provenance records for attribution. Keep the result within the selected definition and the observed evidence.

Read [the bundled definition units](documented-definitions.json) for these exact locations.

## Definitions to inspect

- `pymatching-0013` — Noisy syndromes; retained lines 591–683.
- `ldpc-0032` — Mod2 Linear Algebra; retained lines 932–1269.
- `stim-api-0251` — stim.DemTarget.is_logical_observable_id; retained lines 15186–15209.
- `stim-api-0533` — stim.target_logical_observable_id; retained lines 25699–25727.
- `stim-api-0254` — stim.DemTarget.logical_observable_id; retained lines 15258–15287.

Choose the operation actually defined at these locations, then use the workflow to design its scientific test.

## Context to read

- `ldpc-0012` — Code dimension (number of logical bits).
- `ldpc-0019` — Syndrome decoding.
