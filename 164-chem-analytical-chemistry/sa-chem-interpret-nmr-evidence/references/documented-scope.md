# Documented scope

compare chemical structural hypotheses using calibrated NMR observations.

Start with the scientific question and the smallest useful result. Select exact definitions from [the source-use record](source-use.json). For a software operation, read its retained signature, parameters, return values and conventions before writing a call. For analysis, write the actual equations and assumptions, then test a known-answer case. Use context sources for interpretation and provenance records for attribution. Keep the result within the selected definition and the observed evidence.

Read [the bundled definition units](documented-definitions.json) for these exact locations.

## Definitions to inspect

- `nmrglue:4` — nmrglue/process/proc_autophase.py; retained lines 1546–1914.
- `nmrglue:7` — nmrglue/analysis/peakpick.py; retained lines 976–1545.
- `lmfit:8` — doc/model.rst; retained lines 130–1547.
- `lmfit:6` — doc/constraints.rst; retained lines 2117–2341.

Choose the operation actually defined at these locations, then use the workflow to design its scientific test.

## Context to read

- `rdkit:10` — Docs/Book/source/rdkit.Chem.rdTautomerQuery.rst.
- `rdkit:17` — Docs/Book/source/rdkit.Chem.rdChemReactions.rst.
