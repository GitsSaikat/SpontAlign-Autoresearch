# Documented scope

Test a selected QEC result on fresh data and prespecified conditions.

Start with the scientific question and the smallest useful result. Select exact definitions from [the source-use record](source-use.json). For a software operation, read its retained signature, parameters, return values and conventions before writing a call. For analysis, write the actual equations and assumptions, then test a known-answer case. Use context sources for interpretation and provenance records for attribution. Keep the result within the selected definition and the observed evidence.

Read [the bundled definition units](documented-definitions.json) for these exact locations.

## Definitions to inspect

- `sinter-api-0027` — sinter.TaskStats.with_edits; retained lines 879–897.
- `sinter-api-0031` — sinter.fit_binomial; retained lines 1104–1147.
- `sinter-api-0025` — sinter.TaskStats.to_anon_stats; retained lines 826–851.
- `stim-0200` — 8. Use `sinter` to streamline the Monte Carlo sampling process; retained lines 7571–7638.
- `stim-0201` — 9. Estimate the threshold and footprint of a surface code; retained lines 7639–7860.

Choose the operation actually defined at these locations, then use the workflow to design its scientific test.
