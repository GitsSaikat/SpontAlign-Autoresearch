# Documented scope

Study finite-size crossings and threshold evidence under a declared code/noise/decoder family.

Start with the scientific question and the smallest useful result. Select exact definitions from [the source-use record](source-use.json). For a software operation, read its retained signature, parameters, return values and conventions before writing a call. For analysis, write the actual equations and assumptions, then test a known-answer case. Use context sources for interpretation and provenance records for attribution. Keep the result within the selected definition and the observed evidence.

Read [the bundled definition units](documented-definitions.json) for these exact locations.

## Definitions to inspect

- `stim-0201` — 9. Estimate the threshold and footprint of a surface code; retained lines 7639–7860.
- `sinter-api-0031` — sinter.fit_binomial; retained lines 1104–1147.
- `sinter-api-0040` — sinter.plot_error_rate; retained lines 1602–1673.
- `stim-0199` — 7. Estimate the threshold of a repetition code using Monte Carlo sampling; retained lines 7533–7570.
- `stim-api-0143` — stim.CircuitErrorLocation; retained lines 11835–11864.
- `sinter-api-0028` — sinter.better_sorted_str_terms; retained lines 898–939.

Choose the operation actually defined at these locations, then use the workflow to design its scientific test.

## Context to read

- `pymatching-0014` — Simulating circuit-level noise.
