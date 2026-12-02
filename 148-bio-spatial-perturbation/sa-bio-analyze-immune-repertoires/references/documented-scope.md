# Documented scope

compare receptor repertoires with explicit clonotype and sampling assumptions.

Start with the scientific question and the smallest useful result. Select exact definitions from [the source-use record](source-use.json). For a software operation, read its retained signature, parameters, return values and conventions before writing a call. For analysis, write the actual equations and assumptions, then test a known-answer case. Use context sources for interpretation and provenance records for attribution. Keep the result within the selected definition and the observed evidence.

Read [the bundled definition units](documented-definitions.json) for these exact locations.

## Definitions to inspect

- `scirpy:11` — src/scirpy/tl/_diversity.py; retained lines 881–1041.
- `scirpy:8` — src/scirpy/tl/_clonotypes.py; retained lines 2349–3066.
- `anndata:24` — docs/tutorials/zarr-v3.md; retained lines 1544–1689.
- `scipy:6` — doc/source/tutorial/stats/probability_distributions.rst; retained lines 4242–4884.

Choose the operation actually defined at these locations, then use the workflow to design its scientific test.

## Context to read

- `anndata:16` — docs/tutorials/index.md.
- `scipy:10` — doc/source/tutorial/stats/hypothesis_tests.rst.
