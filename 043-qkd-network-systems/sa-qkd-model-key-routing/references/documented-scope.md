# Documented scope

design and test routing, scheduling, and buffer policies with correct key accounting.

Start with the scientific question and the smallest useful result. Select exact definitions from [the source-use record](source-use.json). For a software operation, read its retained signature, parameters, return values and conventions before writing a call. For analysis, write the actual equations and assumptions, then test a known-answer case. Use context sources for interpretation and provenance records for attribution. Keep the result within the selected definition and the observed evidence.

Read [the bundled definition units](documented-definitions.json) for these exact locations.

## Definitions to inspect

- `qkdnetsim-0044` — doc/figures/pdfs/sim-key-relay.pdf; retained lines 1134–1198.
- `sequence-0414` — BBPSSW_BDS.purification_res(self) -> tuple[float, npt.NDArray]; retained lines 8028–8042.

Choose the operation actually defined at these locations, then use the workflow to design its scientific test.

## Context to read

- `qkdnetsim-0058` — Key Relay Function.
- `qkdnetsim-0053` — Key-Supply Interfaces.
- `qosst-0157` — Helper classes.
