# Documented scope

evaluate molecular organization and transport under explicit physical models.

Start with the scientific question and the smallest useful result. Select exact definitions from [the source-use record](source-use.json). For a software operation, read its retained signature, parameters, return values and conventions before writing a call. For analysis, write the actual equations and assumptions, then test a known-answer case. Use context sources for interpretation and provenance records for attribution. Keep the result within the selected definition and the observed evidence.

Read [the bundled definition units](documented-definitions.json) for these exact locations.

## Definitions to inspect

- `lammps:4` — doc/src/atom_style.rst; retained lines 455–983.
- `lammps:9` — doc/src/Howto_thermostat.rst; retained lines 984–1112.
- `gromacs:7` — docs/reference-manual/algorithms/expanded-ensemble.rst; retained lines 683–726.
- `gromacs:4` — docs/user-guide/force-fields.rst; retained lines 727–869.
- `openmm:7` — wrappers/python/tests/TestExpandedEnsembleSampler.py; retained lines 109–294.
- `openmm:3` — docs-source/api-c++/integrators.rst; retained lines 4–108.

Choose the operation actually defined at these locations, then use the workflow to design its scientific test.
