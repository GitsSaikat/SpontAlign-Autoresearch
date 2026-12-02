# Documented scope

check computational methods before interpreting biological results.

Start with the scientific question and the smallest useful result. Select exact definitions from [the source-use record](source-use.json). For a software operation, read its retained signature, parameters, return values and conventions before writing a call. For analysis, write the actual equations and assumptions, then test a known-answer case. Use context sources for interpretation and provenance records for attribution. Keep the result within the selected definition and the observed evidence.

Read [the bundled definition units](documented-definitions.json) for these exact locations.

## Definitions to inspect

- `scipy:6` — doc/source/tutorial/stats/probability_distributions.rst; retained lines 4242–4884.
- `numpy:8` — doc/source/user/basics.broadcasting.rst; retained lines 76–399.
- `biopython:28` — Doc/Tutorial/chapter_seq_objects.rst; retained lines 7769–8802.
- `biopython:26` — Doc/Tutorial/chapter_seq_annot.rst; retained lines 2281–3491.

Choose the operation actually defined at these locations, then use the workflow to design its scientific test.

## Context to read

- `scipy:10` — doc/source/tutorial/stats/hypothesis_tests.rst.
- `numpy:30` — doc/source/reference/random/examples/cython/extending.pyx.
