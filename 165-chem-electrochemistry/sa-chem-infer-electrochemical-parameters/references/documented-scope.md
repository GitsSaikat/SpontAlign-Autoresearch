# Documented scope

estimate identifiable electrochemical quantities from controlled observations.

Start with the scientific question and the smallest useful result. Select exact definitions from [the source-use record](source-use.json). For a software operation, read its retained signature, parameters, return values and conventions before writing a call. For analysis, write the actual equations and assumptions, then test a known-answer case. Use context sources for interpretation and provenance records for attribution. Keep the result within the selected definition and the observed evidence.

Read [the bundled definition units](documented-definitions.json) for these exact locations.

## Definitions to inspect

- `pybamm:7` — docs/source/api/parameters/thermal_parameters.rst; retained lines 594–606.
- `pymc:13` — examples/case_studies/hierarchical_partial_pooling.ipynb; retained lines 7409–7644.
- `pymc:8` — docs/source/learn/core_notebooks/posterior_predictive.ipynb; retained lines 1789–2399.

Choose the operation actually defined at these locations, then use the workflow to design its scientific test.

## Context to read

- `pybamm:5` — docs/source/api/parameters/index.rst.
- `impedance:5` — docs/source/validation.rst.
- `impedance:9` — docs/source/fitting.rst.
