# Documented scope

evaluate molecular identification from mass-spectrometric evidence.

Start with the scientific question and the smallest useful result. Select exact definitions from [the source-use record](source-use.json). For a software operation, read its retained signature, parameters, return values and conventions before writing a call. For analysis, write the actual equations and assumptions, then test a known-answer case. Use context sources for interpretation and provenance records for attribution. Keep the result within the selected definition and the observed evidence.

Read [the bundled definition units](documented-definitions.json) for these exact locations.

## Definitions to inspect

- `pyopenms:2` — docs/source/user_guide/scoring_spectra_hyperscore.rst; retained lines 623–733.
- `pyopenms:4` — docs/source/user_guide/identification_data.rst; retained lines 734–967.
- `matchms:4` — matchms/Spectrum.py; retained lines 998–1329.
- `matchms:9` — matchms/similarity/BlinkCosine.py; retained lines 447–997.

Choose the operation actually defined at these locations, then use the workflow to design its scientific test.

## Context to read

- `rdkit:10` — Docs/Book/source/rdkit.Chem.rdTautomerQuery.rst.
- `rdkit:17` — Docs/Book/source/rdkit.Chem.rdChemReactions.rst.
