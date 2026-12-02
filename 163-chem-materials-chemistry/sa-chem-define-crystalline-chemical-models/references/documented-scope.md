# Documented scope

preserve composition and symmetry meaning in solid-state studies.

Start with the scientific question and the smallest useful result. Select exact definitions from [the source-use record](source-use.json). For a software operation, read its retained signature, parameters, return values and conventions before writing a call. For analysis, write the actual equations and assumptions, then test a known-answer case. Use context sources for interpretation and provenance records for attribution. Keep the result within the selected definition and the observed evidence.

Read [the bundled definition units](documented-definitions.json) for these exact locations.

## Definitions to inspect

- `pymatgen:4` — src/pymatgen/cli/pmg_structure.py; retained lines 746–878.
- `pymatgen:5` — src/pymatgen/analysis/interfaces/zsl.py; retained lines 879–1251.
- `ase:11` — doc/ase/optimize.rst; retained lines 884–1519.

Choose the operation actually defined at these locations, then use the workflow to design its scientific test.

## Context to read

- `spglib:4` — docs/development/magnetic_symmetry_flags.md.
- `spglib:5` — docs/magnetic_dataset.md.
- `ase:19` — doc/ase/fix_symmetry_example.py.
