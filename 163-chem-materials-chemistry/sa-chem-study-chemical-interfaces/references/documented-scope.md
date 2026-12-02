# Documented scope

test interfacial chemical hypotheses under explicit boundary and state assumptions.

Start with the scientific question and the smallest useful result. Select exact definitions from [the source-use record](source-use.json). For a software operation, read its retained signature, parameters, return values and conventions before writing a call. For analysis, write the actual equations and assumptions, then test a known-answer case. Use context sources for interpretation and provenance records for attribution. Keep the result within the selected definition and the observed evidence.

Read [the bundled definition units](documented-definitions.json) for these exact locations.

## Definitions to inspect

- `ase:13` — doc/ase/constraints.rst; retained lines 2038–2463.
- `ase:14` — ase/gui/constraints.py; retained lines 7647–7688.
- `pymatgen:5` — src/pymatgen/analysis/interfaces/zsl.py; retained lines 879–1251.
- `pymatgen:4` — src/pymatgen/cli/pmg_structure.py; retained lines 746–878.
- `cp2k:21` — docs/methods/optimization/geometry_and_cell_opt.md; retained lines 1075–1607.
- `cp2k:19` — docs/getting-started/foreword-and-faq.md; retained lines 7367–7556.

Choose the operation actually defined at these locations, then use the workflow to design its scientific test.
