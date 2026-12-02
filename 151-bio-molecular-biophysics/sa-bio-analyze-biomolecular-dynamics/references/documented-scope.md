# Documented scope

estimate molecular observables with appropriate sampling uncertainty.

Start with the scientific question and the smallest useful result. Select exact definitions from [the source-use record](source-use.json). For a software operation, read its retained signature, parameters, return values and conventions before writing a call. For analysis, write the actual equations and assumptions, then test a known-answer case. Use context sources for interpretation and provenance records for attribution. Keep the result within the selected definition and the observed evidence.

Read [the bundled definition units](documented-definitions.json) for these exact locations.

## Definitions to inspect

- `mdanalysis:8` — package/doc/sphinx/source/documentation_pages/trajectory_transformations.rst; retained lines 2998–3281.
- `mdanalysis:48` — doc/source/examples/analysis/alignment_and_rms/pairwise_rmsd.ipynb; retained lines 5292–5492.
- `mdtraj:16` — mdtraj/geometry/alignment.py; retained lines 1257–1611.
- `numpy:8` — doc/source/user/basics.broadcasting.rst; retained lines 76–399.
- `numpy:13` — doc/source/reference/random/legacy.rst; retained lines 400–601.

Choose the operation actually defined at these locations, then use the workflow to design its scientific test.

## Context to read

- `mdtraj:4` — docs/load_functions.rst.
