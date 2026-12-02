# Documented scope

assign molecular interactions without losing chemical identity or validity.

Start with the scientific question and the smallest useful result. Select exact definitions from [the source-use record](source-use.json). For a software operation, read its retained signature, parameters, return values and conventions before writing a call. For analysis, write the actual equations and assumptions, then test a known-answer case. Use context sources for interpretation and provenance records for attribution. Keep the result within the selected definition and the observed evidence.

Read [the bundled definition units](documented-definitions.json) for these exact locations.

## Definitions to inspect

- `openff:5` — openff/toolkit/topology/molecule.py; retained lines 7794–13897.
- `openmm:4` — wrappers/python/openmm/mtsintegrator.py; retained lines 3095–3301.
- `openmm:2` — wrappers/python/tests/TestForceField.py; retained lines 597–2874.
- `gromacs:3` — docs/how-to/topology.rst; retained lines 870–998.
- `gromacs:6` — docs/reference-manual/functions/long-range-electrostatics.rst; retained lines 1048–1269.

Choose the operation actually defined at these locations, then use the workflow to design its scientific test.

## Context to read

- `openff:8` — openff/toolkit/data/test_forcefields/ion_charges.offxml.
