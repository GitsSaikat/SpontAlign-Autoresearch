# Documented scope

test whether predictive chemical features support an explanatory claim.

Start with the scientific question and the smallest useful result. Select exact definitions from [the source-use record](source-use.json). For a software operation, read its retained signature, parameters, return values and conventions before writing a call. For analysis, write the actual equations and assumptions, then test a known-answer case. Use context sources for interpretation and provenance records for attribution. Keep the result within the selected definition and the observed evidence.

Read [the bundled definition units](documented-definitions.json) for these exact locations.

## Definitions to inspect

- `chemprop:46` — docs/source/tutorial/cli/train.rst; retained lines 106–506.
- `chemprop:16` — docs/source/tutorial/python/scaling.ipynb; retained lines 714–879.
- `scikit_learn:15` — doc/modules/feature_selection.rst; retained lines 1420–1779.

Choose the operation actually defined at these locations, then use the workflow to design its scientific test.

## Context to read

- `rdkit:10` — Docs/Book/source/rdkit.Chem.rdTautomerQuery.rst.
- `rdkit:17` — Docs/Book/source/rdkit.Chem.rdChemReactions.rst.
- `scikit_learn:39` — examples/feature_selection/plot_rfe_digits.py.
