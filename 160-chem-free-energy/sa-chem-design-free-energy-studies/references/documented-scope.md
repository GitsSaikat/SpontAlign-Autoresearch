# Documented scope

define a physically meaningful free-energy calculation and comparison.

Start with the scientific question and the smallest useful result. Select exact definitions from [the source-use record](source-use.json). For a software operation, read its retained signature, parameters, return values and conventions before writing a call. For analysis, write the actual equations and assumptions, then test a known-answer case. Use context sources for interpretation and provenance records for attribution. Keep the result within the selected definition and the observed evidence.

Read [the bundled definition units](documented-definitions.json) for these exact locations.

## Definitions to inspect

- `openfe:5` — docs/guide/setup/creating_atom_mappings_and_scores.rst; retained lines 878–1008.
- `openff:9` — docs/users/smirnoff.md; retained lines 34–134.
- `pymbar:11` — examples/umbrella-sampling-fes/umbrella-sampling.py; retained lines 57–244.

Choose the operation actually defined at these locations, then use the workflow to design its scientific test.

## Context to read

- `openfe:7` — docs/guide/protocols/index.rst.
- `openff:3` — docs/users/molecule_conversion.md.
- `pymbar:5` — examples/alchemical-free-energy/README.md.
