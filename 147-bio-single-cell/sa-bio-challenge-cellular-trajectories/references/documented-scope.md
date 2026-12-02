# Documented scope

evaluate inferred biological progressions without confusing them with measured time.

Start with the scientific question and the smallest useful result. Select exact definitions from [the source-use record](source-use.json). For a software operation, read its retained signature, parameters, return values and conventions before writing a call. For analysis, write the actual equations and assumptions, then test a known-answer case. Use context sources for interpretation and provenance records for attribution. Keep the result within the selected definition and the observed evidence.

Read [the bundled definition units](documented-definitions.json) for these exact locations.

## Definitions to inspect

- `scanpy:11` — src/scanpy/neighbors/_bbknn.py; retained lines 2625–3023.
- `scanpy:19` — src/scanpy/neighbors/_types.py; retained lines 1361–1499.
- `scipy:6` — doc/source/tutorial/stats/probability_distributions.rst; retained lines 4242–4884.
- `pandas:21` — doc/source/user_guide/groupby.rst; retained lines 10499–12255.
- `pandas:17` — doc/source/user_guide/missing_data.rst; retained lines 7867–8630.

Choose the operation actually defined at these locations, then use the workflow to design its scientific test.

## Context to read

- `scipy:10` — doc/source/tutorial/stats/hypothesis_tests.rst.
