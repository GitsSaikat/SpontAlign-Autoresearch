# Documented scope

study structural and phase hypotheses with explicit reference states.

Start with the scientific question and the smallest useful result. Select exact definitions from [the source-use record](source-use.json). For a software operation, read its retained signature, parameters, return values and conventions before writing a call. For analysis, write the actual equations and assumptions, then test a known-answer case. Use context sources for interpretation and provenance records for attribution. Keep the result within the selected definition and the observed evidence.

Read [the bundled definition units](documented-definitions.json) for these exact locations.

## Definitions to inspect

- `pymatgen:5` — src/pymatgen/cli/pmg_structure.py; retained lines 5406–5539.
- `pymatgen:6` — docs/CHANGES.md; retained lines 424–5078.
- `ase:12` — doc/ase/optimize.rst; retained lines 1078–1714.
- `phonopy:6` — doc/random-displacements.md; retained lines 4676–4932.

Choose the operation actually defined at these locations, then use the workflow to design its scientific test.

## Context to read

- `ase:28` — doc/ase/fix_symmetry_example.py.
- `phonopy:10` — doc/symmetry.md.
