# Documented scope

evaluate tissue organization with appropriate spatial null models.

Start with the scientific question and the smallest useful result. Select exact definitions from [the source-use record](source-use.json). For a software operation, read its retained signature, parameters, return values and conventions before writing a call. For analysis, write the actual equations and assumptions, then test a known-answer case. Use context sources for interpretation and provenance records for attribution. Keep the result within the selected definition and the observed evidence.

Read [the bundled definition units](documented-definitions.json) for these exact locations.

## Definitions to inspect

- `squidpy:5` — src/squidpy/pl/_spatial.py; retained lines 977–1479.
- `spatialdata:13` — src/spatialdata/_core/query/spatial_query.py; retained lines 489–1562.
- `spatialdata:5` — src/spatialdata/_io/io_points.py; retained lines 1563–1689.
- `scipy:6` — doc/source/tutorial/stats/probability_distributions.rst; retained lines 4242–4884.

Choose the operation actually defined at these locations, then use the workflow to design its scientific test.

## Context to read

- `squidpy:4` — docs/modules/gr/spatial_neighbors.md.
- `scipy:10` — doc/source/tutorial/stats/hypothesis_tests.rst.
