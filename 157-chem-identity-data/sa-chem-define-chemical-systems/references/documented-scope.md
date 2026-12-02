# Documented scope

make chemical states and conditions explicit before comparison.

Start with the scientific question and the smallest useful result. Select exact definitions from [the source-use record](source-use.json). For a software operation, read its retained signature, parameters, return values and conventions before writing a call. For analysis, write the actual equations and assumptions, then test a known-answer case. Use context sources for interpretation and provenance records for attribution. Keep the result within the selected definition and the observed evidence.

Read [the bundled definition units](documented-definitions.json) for these exact locations.

## Definitions to inspect

- `rdkit:19` — Code/GraphMol/ChemReactions/Reaction.h; retained lines 355–878.
- `rdkit:7` — Code/GraphMol/Aromaticity.cpp; retained lines 2340–3519.
- `openbabel:23` — Stereochemistry/stereo.rst; retained lines 406–603.
- `openbabel:7` — doc/examples/obforcefield_energy.cpp; retained lines 771–845.
- `pandas:5` — pandas/core/reshape/merge.py; retained lines 5089–8497.

Choose the operation actually defined at these locations, then use the workflow to design its scientific test.

## Context to read

- `pandas:8` — doc/source/reference/groupby.rst.
