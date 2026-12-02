# Documented scope

test physical design hypotheses with verified sensitivities and independent conditions.

Start with the scientific question and the smallest useful result. Select exact definitions from [the source-use record](source-use.json). For a software operation, read its retained signature, parameters, return values and conventions before writing a call. For analysis, write the actual equations and assumptions, then test a known-answer case. Use context sources for interpretation and provenance records for attribution. Keep the result within the selected definition and the observed evidence.

Read [the bundled definition units](documented-definitions.json) for these exact locations.

## Definitions to inspect

- `meep:78` — python/examples/adjoint_optimization/binary_grating_levelset.py; retained lines 3246–3604.
- `meep:80` — python/examples/adjoint_optimization/multilayer_opt.py; retained lines 4175–4593.
- `jax:6` — docs/notebooks/autodiff_remat.md; retained lines 2521–3073.
- `jax:12` — docs/201/precision.md; retained lines 1578–1769.
- `scipy:12` — scipy/integrate/_ivp/tests/test_rk.py; retained lines 7262–7314.
- `scipy:21` — doc/source/tutorial/sparse.rst; retained lines 5072–5303.

Choose the operation actually defined at these locations, then use the workflow to design its scientific test.
