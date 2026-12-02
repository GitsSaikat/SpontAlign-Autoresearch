# Documented scope

explain which scientific conclusions a data study supports.

Start with the scientific question and the smallest useful result. Select exact definitions from [the source-use record](source-use.json). For a software operation, read its retained signature, parameters, return values and conventions before writing a call. For analysis, write the actual equations and assumptions, then test a known-answer case. Use context sources for interpretation and provenance records for attribution. Keep the result within the selected definition and the observed evidence.

Read [the bundled definition units](documented-definitions.json) for these exact locations.

## Definitions to inspect

- `statsmodels-0015` — statsmodels/stats/multitest.py; retained lines 3142–3634.
- `statsmodels-0009` — docs/source/tsa.rst; retained lines 1348–1872.
- `sdmetrics-0008` — sdmetrics/single_column/statistical/category_coverage.py; retained lines 681–740.
- `sdmetrics-0010` — sdmetrics/timeseries/detection.py; retained lines 946–1203.
- `scipy-0006` — doc/source/tutorial/stats/resampling.rst; retained lines 251–362.

Choose the operation actually defined at these locations, then use the workflow to design its scientific test.

## Context to read

- `scipy-0004` — doc/source/tutorial/stats.rst.
