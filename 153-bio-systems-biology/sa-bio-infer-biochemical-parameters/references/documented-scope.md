# Documented scope

estimate identifiable biochemical parameters from imperfect observations.

Start with the scientific question and the smallest useful result. Select exact definitions from [the source-use record](source-use.json). For a software operation, read its retained signature, parameters, return values and conventions before writing a call. For analysis, write the actual equations and assumptions, then test a known-answer case. Use context sources for interpretation and provenance records for attribution. Keep the result within the selected definition and the observed evidence.

Read [the bundled definition units](documented-definitions.json) for these exact locations.

## Definitions to inspect

- `tellurium:16` — docs/_notebooks/core/parameter_scan.rst; retained lines 3778–3858.
- `tellurium:61` — docs/_notebooks/core/plot2DParameterScan.rst; retained lines 3736–3777.
- `pymc:15` — examples/case_studies/hierarchical_partial_pooling.ipynb; retained lines 7174–7427.
- `pymc:6` — docs/source/learn/core_notebooks/posterior_predictive.ipynb; retained lines 672–1338.

Choose the operation actually defined at these locations, then use the workflow to design its scientific test.

## Context to read

- `pysb:13` — doc/examples/mymodel2.py.
- `pysb:14` — doc/examples/mymodel3.py.
