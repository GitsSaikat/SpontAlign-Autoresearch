# Documented scope

estimate biological responses while preserving perturbation assignment and controls.

Start with the scientific question and the smallest useful result. Select exact definitions from [the source-use record](source-use.json). For a software operation, read its retained signature, parameters, return values and conventions before writing a call. For analysis, write the actual equations and assumptions, then test a known-answer case. Use context sources for interpretation and provenance records for attribution. Keep the result within the selected definition and the observed evidence.

Read [the bundled definition units](documented-definitions.json) for these exact locations.

## Definitions to inspect

- `pertpy:8` — src/pertpy/tools/_distances/_distance_tests.py; retained lines 540–874.
- `pertpy:7` — src/pertpy/tools/_distances/_distances.py; retained lines 1598–3230.
- `scvi_tools:10` — docs/user_guide/background/differential_expression.md; retained lines 318–549.
- `scvi_tools:12` — docs/user_guide/use_case/scvi_criticism.md; retained lines 46–90.
- `pandas:21` — doc/source/user_guide/groupby.rst; retained lines 10499–12255.
- `pandas:17` — doc/source/user_guide/missing_data.rst; retained lines 7867–8630.

Choose the operation actually defined at these locations, then use the workflow to design its scientific test.
