# Documented scope

evaluate structural hypotheses using calibrated diffraction and refinement.

Start with the scientific question and the smallest useful result. Select exact definitions from [the source-use record](source-use.json). For a software operation, read its retained signature, parameters, return values and conventions before writing a call. For analysis, write the actual equations and assumptions, then test a known-answer case. Use context sources for interpretation and provenance records for attribution. Keep the result within the selected definition and the observed evidence.

Read [the bundled definition units](documented-definitions.json) for these exact locations.

## Definitions to inspect

- `pyfai:8` — doc/source/calibration.rst; retained lines 296–414.
- `pyfai:6` — doc/source/geometry.rst; retained lines 415–544.
- `gsas_ii:5` — GSASII/NIST_profile/profile_functions_class.py; retained lines 9295–10753.

Choose the operation actually defined at these locations, then use the workflow to design its scientific test.

## Context to read

- `spglib:5` — docs/magnetic_dataset.md.
- `spglib:4` — docs/development/magnetic_symmetry_flags.md.
