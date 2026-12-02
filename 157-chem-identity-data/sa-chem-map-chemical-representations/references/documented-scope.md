# Documented scope

test atom, topology and feature correspondence across chemical tools.

Start with the scientific question and the smallest useful result. Select exact definitions from [the source-use record](source-use.json). For a software operation, read its retained signature, parameters, return values and conventions before writing a call. For analysis, write the actual equations and assumptions, then test a known-answer case. Use context sources for interpretation and provenance records for attribution. Keep the result within the selected definition and the observed evidence.

Read [the bundled definition units](documented-definitions.json) for these exact locations.

## Definitions to inspect

- `rdkit:19` — Code/GraphMol/ChemReactions/Reaction.h; retained lines 355–878.
- `rdkit:6` — Code/GraphMol/ChemReactions/SanitizeRxn.h; retained lines 879–1064.
- `openbabel:23` — Stereochemistry/stereo.rst; retained lines 406–603.
- `openbabel:4` — include/openbabel/stereo/stereo.h; retained lines 10281–11457.
- `openff:5` — openff/toolkit/topology/molecule.py; retained lines 7794–13897.

Choose the operation actually defined at these locations, then use the workflow to design its scientific test.

## Context to read

- `openff:3` — docs/users/molecule_conversion.md.
