# Documented scope

align finance uncertainty with dependence and researcher selection.

Start with the scientific question and the smallest useful result. Select exact definitions from [the source-use record](source-use.json). For a software operation, read its retained signature, parameters, return values and conventions before writing a call. For analysis, write the actual equations and assumptions, then test a known-answer case. Use context sources for interpretation and provenance records for attribution. Keep the result within the selected definition and the observed evidence.

Read [the bundled definition units](documented-definitions.json) for these exact locations.

## Definitions to inspect

- `arch:38` — arch/bootstrap/multiple_comparison.py; retained lines 18076–19388.
- `arch:32` — doc/source/bootstrap/parameter-covariance-estimation.rst; retained lines 16619–16690.
- `statsmodels:17` — docs/source/statespace.rst; retained lines 3166–4073.
- `statsmodels:18` — examples/python/statespace_news.py; retained lines 4086–4749.
- `linearmodels:23` — linearmodels/iv/covariance.py; retained lines 8679–9683.
- `linearmodels:24` — linearmodels/panel/covariance.py; retained lines 9696–10885.

Choose the operation actually defined at these locations, then use the workflow to design its scientific test.
