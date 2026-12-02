# Documented scope

test biological compound models on realistic held-out chemical data.

Start with the scientific question and the smallest useful result. Select exact definitions from [the source-use record](source-use.json). For a software operation, read its retained signature, parameters, return values and conventions before writing a call. For analysis, write the actual equations and assumptions, then test a known-answer case. Use context sources for interpretation and provenance records for attribution. Keep the result within the selected definition and the observed evidence.

Read [the bundled definition units](documented-definitions.json) for these exact locations.

## Definitions to inspect

- `rdkit:4` — Docs/Book/GettingStartedInPython.rst; retained lines 4301–8508.
- `rdkit:3` — Docs/Book/RDKit_Book.rst; retained lines 45–3166.
- `scipy:6` — doc/source/tutorial/stats/probability_distributions.rst; retained lines 4242–4884.

Choose the operation actually defined at these locations, then use the workflow to design its scientific test.

## Context to read

- `deepchem:16` — examples/splitters/scaffold_split.py.
- `deepchem:17` — examples/datasets/scaffold_split_print.py.
- `scipy:10` — doc/source/tutorial/stats/hypothesis_tests.rst.
