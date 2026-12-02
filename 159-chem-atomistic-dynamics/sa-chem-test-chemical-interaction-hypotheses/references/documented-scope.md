# Documented scope

distinguish structural contacts from thermodynamic or kinetic interaction claims.

Start with the scientific question and the smallest useful result. Select exact definitions from [the source-use record](source-use.json). For a software operation, read its retained signature, parameters, return values and conventions before writing a call. For analysis, write the actual equations and assumptions, then test a known-answer case. Use context sources for interpretation and provenance records for attribution. Keep the result within the selected definition and the observed evidence.

Read [the bundled definition units](documented-definitions.json) for these exact locations.

## Definitions to inspect

- `mdanalysis:38` — doc/source/examples/analysis/distances_and_contacts/contacts_within_cutoff.ipynb; retained lines 4364–4520.
- `mdanalysis:35` — doc/source/examples/analysis/distances_and_contacts/contacts_custom.ipynb; retained lines 4521–4686.
- `mdtraj:8` — mdtraj/geometry/distance.py; retained lines 3646–4257.
- `mdtraj:3` — docs/hdf5_format.rst; retained lines 515–888.

Choose the operation actually defined at these locations, then use the workflow to design its scientific test.

## Context to read

- `rdkit:10` — Docs/Book/source/rdkit.Chem.rdTautomerQuery.rst.
- `rdkit:17` — Docs/Book/source/rdkit.Chem.rdChemReactions.rst.
