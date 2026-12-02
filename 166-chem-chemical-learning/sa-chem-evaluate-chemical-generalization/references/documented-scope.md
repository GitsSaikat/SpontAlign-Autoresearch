# Documented scope

test chemical models on genuinely new compounds and conditions.

Start with the scientific question and the smallest useful result. Select exact definitions from [the source-use record](source-use.json). For a software operation, read its retained signature, parameters, return values and conventions before writing a call. For analysis, write the actual equations and assumptions, then test a known-answer case. Use context sources for interpretation and provenance records for attribution. Keep the result within the selected definition and the observed evidence.

Read [the bundled definition units](documented-definitions.json) for these exact locations.

## Definitions to inspect

- `chemprop:14` — docs/source/tutorial/python/data/splitting.ipynb; retained lines 3717–3960.
- `chemprop:17` — examples/uncertainty.ipynb; retained lines 5162–5757.
- `deepchem:11` — deepchem/splits/tests/test_scaffold_splitter.py; retained lines 3090–3134.
- `scikit_learn:18` — doc/modules/calibration.rst; retained lines 2696–3087.
- `scikit_learn:44` — examples/calibration/plot_calibration_multiclass.py; retained lines 3107–3570.

Choose the operation actually defined at these locations, then use the workflow to design its scientific test.

## Context to read

- `deepchem:10` — examples/splitters/scaffold_split.py.
