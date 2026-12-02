# Documented scope

evaluate structural and simulation evidence for molecular interactions.

Start with the scientific question and the smallest useful result. Select exact definitions from [the source-use record](source-use.json). For a software operation, read its retained signature, parameters, return values and conventions before writing a call. For analysis, write the actual equations and assumptions, then test a known-answer case. Use context sources for interpretation and provenance records for attribution. Keep the result within the selected definition and the observed evidence.

Read [the bundled definition units](documented-definitions.json) for these exact locations.

## Definitions to inspect

- `rdkit:4` — Docs/Book/GettingStartedInPython.rst; retained lines 4301–8508.
- `rdkit:3` — Docs/Book/RDKit_Book.rst; retained lines 45–3166.
- `mdanalysis:51` — doc/source/examples/analysis/distances_and_contacts/contacts_q1q2.ipynb; retained lines 4606–4785.
- `mdtraj:10` — mdtraj/geometry/distance.py; retained lines 3188–3800.

Choose the operation actually defined at these locations, then use the workflow to design its scientific test.

## Context to read

- `mdanalysis:50` — doc/source/examples/analysis/distances_and_contacts/README.rst.
- `mdtraj:21` — docs/examples/native-contact.rst.
