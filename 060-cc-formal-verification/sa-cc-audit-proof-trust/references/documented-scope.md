# Documented scope

check whether a machine-checked result supports the scientific claim being made.

Start with the scientific question and the smallest useful result. Select exact definitions from [the source-use record](source-use.json). For a software operation, read its retained signature, parameters, return values and conventions before writing a call. For analysis, write the actual equations and assumptions, then test a known-answer case. Use context sources for interpretation and provenance records for attribution. Keep the result within the selected definition and the observed evidence.

Read [the bundled definition units](documented-definitions.json) for these exact locations.

## Definitions to inspect

- `lean-0001` — Recursive definitions and termination; retained lines 19–4718.
- `mathlib-0001` — Big-O, little-o and Theta definitions; retained lines 19–416.
- `coq_complexity-0004` — theories/Complexity/Definitions.v; retained lines 691–878.

Choose the operation actually defined at these locations, then use the workflow to design its scientific test.
