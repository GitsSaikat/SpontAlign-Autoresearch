# Documented scope

develop predictive models with chemically meaningful targets and controls.

Start with the scientific question and the smallest useful result. Select exact definitions from [the source-use record](source-use.json). For a software operation, read its retained signature, parameters, return values and conventions before writing a call. For analysis, write the actual equations and assumptions, then test a known-answer case. Use context sources for interpretation and provenance records for attribution. Keep the result within the selected definition and the observed evidence.

Read [the bundled definition units](documented-definitions.json) for these exact locations.

## Definitions to inspect

- `deepchem:11` — deepchem/splits/tests/test_scaffold_splitter.py; retained lines 3090–3134.
- `chemprop:14` — docs/source/tutorial/python/data/splitting.ipynb; retained lines 3717–3960.
- `chemprop:12` — docs/source/tutorial/python/models/message_passing.ipynb; retained lines 3599–3716.
- `scikit_learn:41` — examples/feature_selection/plot_select_from_model_diabetes.py; retained lines 3829–4029.
- `scikit_learn:15` — doc/modules/feature_selection.rst; retained lines 1420–1779.

Choose the operation actually defined at these locations, then use the workflow to design its scientific test.

## Context to read

- `rdkit:10` — Docs/Book/source/rdkit.Chem.rdTautomerQuery.rst.
- `rdkit:17` — Docs/Book/source/rdkit.Chem.rdChemReactions.rst.
- `deepchem:10` — examples/splitters/scaffold_split.py.
