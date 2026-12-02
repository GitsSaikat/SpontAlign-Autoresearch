# Documented scope

choose measurements that reduce consequential physical uncertainty.

Start with the scientific question and the smallest useful result. Select exact definitions from [the source-use record](source-use.json). For a software operation, read its retained signature, parameters, return values and conventions before writing a call. For analysis, write the actual equations and assumptions, then test a known-answer case. Use context sources for interpretation and provenance records for attribution. Keep the result within the selected definition and the observed evidence.

Read [the bundled definition units](documented-definitions.json) for these exact locations.

## Definitions to inspect

- `scipy:14` — doc/source/tutorial/examples/optimize_global_1.py; retained lines 3390–3448.
- `scipy:47` — doc/source/tutorial/examples/optimize_global_2.py; retained lines 2656–2689.
- `emcee:4` — src/emcee/ensemble.py; retained lines 170–892.
- `jax:10` — docs/101/random.md; retained lines 1770–2019.
- `jax:14` — docs/301/custom-jvp-vjp.md; retained lines 3074–3876.

Choose the operation actually defined at these locations, then use the workflow to design its scientific test.

## Context to read

- `emcee:6` — docs/user/autocorr.rst.
