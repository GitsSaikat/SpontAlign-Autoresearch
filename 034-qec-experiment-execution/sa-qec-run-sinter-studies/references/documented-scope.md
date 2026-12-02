# Documented scope

Collect resumable QEC Monte Carlo results with explicit task identity and sampling semantics.

Start with the scientific question and the smallest useful result. Select exact definitions from [the source-use record](source-use.json). For a software operation, read its retained signature, parameters, return values and conventions before writing a call. For analysis, write the actual equations and assumptions, then test a known-answer case. Use context sources for interpretation and provenance records for attribution. Keep the result within the selected definition and the observed evidence.

Read [the bundled definition units](documented-definitions.json) for these exact locations.

## Definitions to inspect

- `sinter-api-0029` — sinter.collect; retained lines 940–1074.
- `sinter-api-0027` — sinter.TaskStats.with_edits; retained lines 879–897.
- `sinter-api-0025` — sinter.TaskStats.to_anon_stats; retained lines 826–851.
- `stim-api-0262` — stim.DetectorErrorModel; retained lines 15472–15539.
- `stim-0200` — 8. Use `sinter` to streamline the Monte Carlo sampling process; retained lines 7571–7638.
- `stim-0201` — 9. Estimate the threshold and footprint of a surface code; retained lines 7639–7860.

Choose the operation actually defined at these locations, then use the workflow to design its scientific test.
