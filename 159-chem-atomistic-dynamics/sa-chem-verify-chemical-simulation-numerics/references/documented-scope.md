# Documented scope

separate numerical integration error from chemical-model behavior.

Start with the scientific question and the smallest useful result. Select exact definitions from [the source-use record](source-use.json). For a software operation, read its retained signature, parameters, return values and conventions before writing a call. For analysis, write the actual equations and assumptions, then test a known-answer case. Use context sources for interpretation and provenance records for attribution. Keep the result within the selected definition and the observed evidence.

Read [the bundled definition units](documented-definitions.json) for these exact locations.

## Definitions to inspect

- `openmm:5` — wrappers/python/tests/validateConstraints.py; retained lines 2968–3094.
- `openmm:3` — docs-source/api-c++/integrators.rst; retained lines 4–108.
- `lammps:3` — doc/src/units.rst; retained lines 1584–1840.
- `lammps:4` — doc/src/atom_style.rst; retained lines 455–983.
- `ase:13` — doc/ase/constraints.rst; retained lines 2038–2463.
- `ase:14` — ase/gui/constraints.py; retained lines 7647–7688.

Choose the operation actually defined at these locations, then use the workflow to design its scientific test.
