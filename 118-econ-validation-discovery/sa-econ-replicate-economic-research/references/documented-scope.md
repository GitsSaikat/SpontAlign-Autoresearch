# Documented scope

reproduce economic findings and explain discrepancies.

Start with the scientific question and the smallest useful result. Select exact definitions from [the source-use record](source-use.json). For a software operation, read its retained signature, parameters, return values and conventions before writing a call. For analysis, write the actual equations and assumptions, then test a known-answer case. Use context sources for interpretation and provenance records for attribution. Keep the result within the selected definition and the observed evidence.

Read [the bundled definition units](documented-definitions.json) for these exact locations.

## Definitions to inspect

- `statsmodels-0008` — statespace.rst; retained lines 1051–1960.
- `statsmodels-0013` — robust_models_0.py; retained lines 3001–3157.
- `fixest-0005` — man/feglm.Rd; retained lines 372–1124.
- `fixest-0006` — man/feols.Rd; retained lines 1130–1977.
- `linearmodels-0011` — covariance.py; retained lines 1710–2336.
- `linearmodels-0010` — system_formulas.ipynb; retained lines 1601–1703.

Choose the operation actually defined at these locations, then use the workflow to design its scientific test.
