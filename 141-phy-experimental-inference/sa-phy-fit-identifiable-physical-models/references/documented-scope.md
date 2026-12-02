# Documented scope

infer physical parameters with explicit measurement and nuisance models.

Start with the scientific question and the smallest useful result. Select exact definitions from [the source-use record](source-use.json). For a software operation, read its retained signature, parameters, return values and conventions before writing a call. For analysis, write the actual equations and assumptions, then test a known-answer case. Use context sources for interpretation and provenance records for attribution. Keep the result within the selected definition and the observed evidence.

Read [the bundled definition units](documented-definitions.json) for these exact locations.

## Definitions to inspect

- `lmfit:13` — doc/confidence.rst; retained lines 400–826.
- `lmfit:5` — doc/parameters.rst; retained lines 980–1123.
- `iminuit:6` — src/iminuit/cost.py; retained lines 3989–6634.
- `iminuit:11` — doc/plots/mnprofile.py; retained lines 1763–1784.
- `scipy:14` — doc/source/tutorial/examples/optimize_global_1.py; retained lines 3390–3448.
- `scipy:47` — doc/source/tutorial/examples/optimize_global_2.py; retained lines 2656–2689.

Choose the operation actually defined at these locations, then use the workflow to design its scientific test.
