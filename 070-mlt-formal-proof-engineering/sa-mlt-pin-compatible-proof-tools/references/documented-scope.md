# Documented scope

construct an isolated compatible proof environment from heterogeneous Lean and other assistant references.

Start with the scientific question and the smallest useful result. Select exact definitions from [the source-use record](source-use.json). For a software operation, read its retained signature, parameters, return values and conventions before writing a call. For analysis, write the actual equations and assumptions, then test a known-answer case. Use context sources for interpretation and provenance records for attribution. Keep the result within the selected definition and the observed evidence.

Read [the bundled definition units](documented-definitions.json) for these exact locations.

## Definitions to inspect

- `mathlib-0002` — lakefile.lean; retained lines 38–262.
- `scilean-0002` — lakefile.lean; retained lines 132–283.

Choose the operation actually defined at these locations, then use the workflow to design its scientific test.

## Context to read

- `pantograph-0002` — lakefile.lean.
- `aesop-0002` — lakefile.toml.
- `leansearchclient-0002` — lakefile.toml.
- `leandojo-0002` — lean-toolchain.
