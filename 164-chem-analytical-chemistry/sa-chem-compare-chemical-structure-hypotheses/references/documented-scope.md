# Documented scope

combine independent chemical evidence without overstating structural certainty.

Start with the scientific question and the smallest useful result. Select exact definitions from [the source-use record](source-use.json). For a software operation, read its retained signature, parameters, return values and conventions before writing a call. For analysis, write the actual equations and assumptions, then test a known-answer case. Use context sources for interpretation and provenance records for attribution. Keep the result within the selected definition and the observed evidence.

Read [the bundled definition units](documented-definitions.json) for these exact locations.

## Definitions to inspect

- `rdkit:20` — Code/GraphMol/FMCS/SubstructureCache.h; retained lines 1703–1882.
- `nmrglue:5` — doc/source/examples/peakpick.rst; retained lines 228–269.
- `nmrglue:11` — doc/source/examples/fitting_t1_data.rst; retained lines 51–124.
- `matchms:4` — matchms/Spectrum.py; retained lines 998–1329.
- `matchms:9` — matchms/similarity/BlinkCosine.py; retained lines 447–997.

Choose the operation actually defined at these locations, then use the workflow to design its scientific test.

## Context to read

- `rdkit:10` — Docs/Book/source/rdkit.Chem.rdTautomerQuery.rst.
