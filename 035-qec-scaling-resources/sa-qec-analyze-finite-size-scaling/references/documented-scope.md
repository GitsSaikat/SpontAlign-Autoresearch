# Documented scope

Check how conclusions depend on code size, rounds, rate, and finite-size corrections.

Start with the scientific question and the smallest useful result. Select exact definitions from [the source-use record](source-use.json). For a software operation, read its retained signature, parameters, return values and conventions before writing a call. For analysis, write the actual equations and assumptions, then test a known-answer case. Use context sources for interpretation and provenance records for attribution. Keep the result within the selected definition and the observed evidence.

Read [the bundled definition units](documented-definitions.json) for these exact locations.

## Definitions to inspect

- `sinter-api-0040` — sinter.plot_error_rate; retained lines 1602–1673.
- `sinter-api-0024` — sinter.TaskStats; retained lines 778–825.
- `sinter-api-0027` — sinter.TaskStats.with_edits; retained lines 879–897.
- `ldpc-0013` — Code distance; retained lines 198–231.
- `stim-api-0143` — stim.CircuitErrorLocation; retained lines 11835–11864.
- `stim-api-0110` — stim.Circuit.flow_generators; retained lines 9852–9909.
- `stim-api-0280` — stim.DetectorErrorModel.diagram; retained lines 16115–16175.

Choose the operation actually defined at these locations, then use the workflow to design its scientific test.
