# Documented scope

Determine exact or bounded code/circuit distance and classify harmful residual operators.

Start with the scientific question and the smallest useful result. Select exact definitions from [the source-use record](source-use.json). For a software operation, read its retained signature, parameters, return values and conventions before writing a call. For analysis, write the actual equations and assumptions, then test a known-answer case. Use context sources for interpretation and provenance records for attribution. Keep the result within the selected definition and the observed evidence.

Read [the bundled definition units](documented-definitions.json) for these exact locations.

## Definitions to inspect

- `stim-api-0130` — stim.Circuit.search_for_undetectable_logical_errors; retained lines 10902–11001.
- `ldpc-0032` — Mod2 Linear Algebra; retained lines 932–1269.
- `stim-api-0132` — stim.Circuit.shortest_graphlike_error; retained lines 11076–11152.
- `stim-api-0288` — stim.DetectorErrorModel.shortest_graphlike_error; retained lines 16441–16536.
- `sinter-api-0018` — sinter.Task; retained lines 547–600.
- `sinter-api-0019` — sinter.Task.__init__; retained lines 601–666.

Choose the operation actually defined at these locations, then use the workflow to design its scientific test.

## Context to read

- `ldpc-0012` — Code dimension (number of logical bits).
