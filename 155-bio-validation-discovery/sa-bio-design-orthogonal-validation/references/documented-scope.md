# Documented scope

choose independent evidence for a biological mechanism.

Start with the scientific question and the smallest useful result. Select exact definitions from [the source-use record](source-use.json). For a software operation, read its retained signature, parameters, return values and conventions before writing a call. For analysis, write the actual equations and assumptions, then test a known-answer case. Use context sources for interpretation and provenance records for attribution. Keep the result within the selected definition and the observed evidence.

Read [the bundled definition units](documented-definitions.json) for these exact locations.

## Definitions to inspect

- `scipy:11` — doc/source/tutorial/optimize.rst; retained lines 4885–7039.
- `scipy:24` — scipy/integrate/_ivp/tests/test_rk.py; retained lines 7126–7178.
- `pandas:21` — doc/source/user_guide/groupby.rst; retained lines 10499–12255.
- `pandas:17` — doc/source/user_guide/missing_data.rst; retained lines 7867–8630.

Choose the operation actually defined at these locations, then use the workflow to design its scientific test.

## Context to read

- `pysb:4` — pysb/examples/expression_observables.py.
- `pysb:15` — doc/examples/mymodel4.py.
