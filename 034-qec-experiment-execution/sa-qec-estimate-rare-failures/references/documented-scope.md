# Documented scope

Plan and interpret low logical-error estimates without false zero-error claims.

Start with the scientific question and the smallest useful result. Select exact definitions from [the source-use record](source-use.json). For a software operation, read its retained signature, parameters, return values and conventions before writing a call. For analysis, write the actual equations and assumptions, then test a known-answer case. Use context sources for interpretation and provenance records for attribution. Keep the result within the selected definition and the observed evidence.

Read [the bundled definition units](documented-definitions.json) for these exact locations.

## Definitions to inspect

- `sinter-api-0027` — sinter.TaskStats.with_edits; retained lines 879–897.
- `sinter-api-0031` — sinter.fit_binomial; retained lines 1104–1147.
- `sinter-api-0035` — sinter.iter_collect; retained lines 1267–1392.
- `stim-api-0129` — stim.Circuit.reference_sample; retained lines 10863–10901.
- `stim-api-0132` — stim.Circuit.shortest_graphlike_error; retained lines 11076–11152.
- `stim-api-0130` — stim.Circuit.search_for_undetectable_logical_errors; retained lines 10902–11001.

Choose the operation actually defined at these locations, then use the workflow to design its scientific test.
