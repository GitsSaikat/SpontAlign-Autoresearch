# Documented scope

evaluate chemical phase preferences with consistent reference and thermodynamic models.

Start with the scientific question and the smallest useful result. Select exact definitions from [the source-use record](source-use.json). For a software operation, read its retained signature, parameters, return values and conventions before writing a call. For analysis, write the actual equations and assumptions, then test a known-answer case. Use context sources for interpretation and provenance records for attribution. Keep the result within the selected definition and the observed evidence.

Read [the bundled definition units](documented-definitions.json) for these exact locations.

## Definitions to inspect

- `pymatgen:4` — src/pymatgen/cli/pmg_structure.py; retained lines 746–878.
- `pymatgen:5` — src/pymatgen/analysis/interfaces/zsl.py; retained lines 879–1251.
- `phonopy:15` — doc/aniso-thermal-expansion.md; retained lines 39–2023.
- `phonopy:4` — doc/random-displacements.md; retained lines 2024–2279.
- `cp2k:19` — docs/getting-started/foreword-and-faq.md; retained lines 7367–7556.
- `cp2k:34` — docs/methods/electronic_structure/molecular_orbitals.md; retained lines 2594–3077.

Choose the operation actually defined at these locations, then use the workflow to design its scientific test.
