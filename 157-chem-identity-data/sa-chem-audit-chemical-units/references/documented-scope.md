# Documented scope

prevent unit and normalization errors in chemical comparisons.

Start with the scientific question and the smallest useful result. Select exact definitions from [the source-use record](source-use.json). For a software operation, read its retained signature, parameters, return values and conventions before writing a call. For analysis, write the actual equations and assumptions, then test a known-answer case. Use context sources for interpretation and provenance records for attribution. Keep the result within the selected definition and the observed evidence.

Read [the bundled definition units](documented-definitions.json) for these exact locations.

## Definitions to inspect

- `ase:9` — doc/ase/units.rst; retained lines 2506–2593.
- `ase:10` — ase/units.py; retained lines 7689–8004.
- `chemicals:10` — chemicals/viscosity.py; retained lines 3007–6231.

Choose the operation actually defined at these locations, then use the workflow to design its scientific test.

## Context to read

- `chemicals:9` — docs/chemicals.viscosity.rst.
