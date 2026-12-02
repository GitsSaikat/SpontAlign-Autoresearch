# Documented scope

investigate a biological question through a bounded scientific cycle.

Start with the scientific question and the smallest useful result. Select exact definitions from [the source-use record](source-use.json). For a software operation, read its retained signature, parameters, return values and conventions before writing a call. For analysis, write the actual equations and assumptions, then test a known-answer case. Use context sources for interpretation and provenance records for attribution. Keep the result within the selected definition and the observed evidence.

Read [the bundled definition units](documented-definitions.json) for these exact locations.

## Definitions to inspect

- `biopython:28` — Doc/Tutorial/chapter_seq_objects.rst; retained lines 7769–8802.
- `biopython:26` — Doc/Tutorial/chapter_seq_annot.rst; retained lines 2281–3491.
- `scipy:6` — doc/source/tutorial/stats/probability_distributions.rst; retained lines 4242–4884.
- `pymc:15` — examples/case_studies/hierarchical_partial_pooling.ipynb; retained lines 7174–7427.
- `pymc:6` — docs/source/learn/core_notebooks/posterior_predictive.ipynb; retained lines 672–1338.

Choose the operation actually defined at these locations, then use the workflow to design its scientific test.

## Context to read

- `scipy:10` — doc/source/tutorial/stats/hypothesis_tests.rst.
