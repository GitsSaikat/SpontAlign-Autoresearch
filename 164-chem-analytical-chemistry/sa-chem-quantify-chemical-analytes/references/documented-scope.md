# Documented scope

estimate chemical abundance with valid calibration and uncertainty.

Start with the scientific question and the smallest useful result. Select exact definitions from [the source-use record](source-use.json). For a software operation, read its retained signature, parameters, return values and conventions before writing a call. For analysis, write the actual equations and assumptions, then test a known-answer case. Use context sources for interpretation and provenance records for attribution. Keep the result within the selected definition and the observed evidence.

Read [the bundled definition units](documented-definitions.json) for these exact locations.

## Definitions to inspect

- `lmfit:8` — doc/model.rst; retained lines 130–1547.
- `lmfit:11` — doc/confidence.rst; retained lines 1548–1973.
- `pyopenms:3` — docs/source/user_guide/mzml_files.rst; retained lines 390–622.
- `pyopenms:2` — docs/source/user_guide/scoring_spectra_hyperscore.rst; retained lines 623–733.
- `pandas:5` — pandas/core/reshape/merge.py; retained lines 5089–8497.

Choose the operation actually defined at these locations, then use the workflow to design its scientific test.

## Context to read

- `pandas:8` — doc/source/reference/groupby.rst.
