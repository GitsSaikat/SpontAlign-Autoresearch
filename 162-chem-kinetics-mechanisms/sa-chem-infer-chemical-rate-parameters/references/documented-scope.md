# Documented scope

estimate identifiable kinetic quantities from chemical measurements.

Start with the scientific question and the smallest useful result. Select exact definitions from [the source-use record](source-use.json). For a software operation, read its retained signature, parameters, return values and conventions before writing a call. For analysis, write the actual equations and assumptions, then test a known-answer case. Use context sources for interpretation and provenance records for attribution. Keep the result within the selected definition and the observed evidence.

Read [the bundled definition units](documented-definitions.json) for these exact locations.

## Definitions to inspect

- `cantera:17` — doc/sphinx/reference/onedim/nonlinear-solver.md; retained lines 81–495.
- `lmfit:4` — doc/parameters.rst; retained lines 1974–2116.
- `lmfit:5` — lmfit/parameter.py; retained lines 5154–6395.
- `pymc:13` — examples/case_studies/hierarchical_partial_pooling.ipynb; retained lines 7409–7644.
- `pymc:8` — docs/source/learn/core_notebooks/posterior_predictive.ipynb; retained lines 1789–2399.

Choose the operation actually defined at these locations, then use the workflow to design its scientific test.

## Context to read

- `cantera:16` — samples/python/reactors/sensitivity1.py.
