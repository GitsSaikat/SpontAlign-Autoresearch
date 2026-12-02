# Documented scope

check chemical free-energy ledgers and cycles under compatible conventions.

Start with the scientific question and the smallest useful result. Select exact definitions from [the source-use record](source-use.json). For a software operation, read its retained signature, parameters, return values and conventions before writing a call. For analysis, write the actual equations and assumptions, then test a known-answer case. Use context sources for interpretation and provenance records for attribution. Keep the result within the selected definition and the observed evidence.

Read [the bundled definition units](documented-definitions.json) for these exact locations.

## Definitions to inspect

- `thermo:4` — thermo/eos.py; retained lines 5922–16787.
- `thermo:6` — thermo/activity.py; retained lines 1110–2503.
- `cantera:5` — interfaces/cython/cantera/thermo.py; retained lines 4578–7333.
- `cantera:6` — doc/sphinx/yaml/reactions.md; retained lines 496–1424.

Choose the operation actually defined at these locations, then use the workflow to design its scientific test.
