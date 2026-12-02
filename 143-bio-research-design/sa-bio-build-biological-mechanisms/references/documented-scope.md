# Documented scope

translate biological intuition into rival quantitative models.

Start with the scientific question and the smallest useful result. Select exact definitions from [the source-use record](source-use.json). For a software operation, read its retained signature, parameters, return values and conventions before writing a call. For analysis, write the actual equations and assumptions, then test a known-answer case. Use context sources for interpretation and provenance records for attribution. Keep the result within the selected definition and the observed evidence.

Read [the bundled definition units](documented-definitions.json) for these exact locations.

## Definitions to inspect

- `pysb:16` — doc/examples/mymodel5.py; retained lines 321–376.
- `tellurium:16` — docs/_notebooks/core/parameter_scan.rst; retained lines 3778–3858.
- `tellurium:61` — docs/_notebooks/core/plot2DParameterScan.rst; retained lines 3736–3777.
- `scipy:11` — doc/source/tutorial/optimize.rst; retained lines 4885–7039.
- `scipy:24` — scipy/integrate/_ivp/tests/test_rk.py; retained lines 7126–7178.

Choose the operation actually defined at these locations, then use the workflow to design its scientific test.

## Context to read

- `pysb:4` — pysb/examples/expression_observables.py.
