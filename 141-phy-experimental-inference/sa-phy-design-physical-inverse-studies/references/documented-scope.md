# Documented scope

infer hidden physical structure without confusing regularization with evidence.

Start with the scientific question and the smallest useful result. Select exact definitions from [the source-use record](source-use.json). For a software operation, read its retained signature, parameters, return values and conventions before writing a call. For analysis, write the actual equations and assumptions, then test a known-answer case. Use context sources for interpretation and provenance records for attribution. Keep the result within the selected definition and the observed evidence.

Read [the bundled definition units](documented-definitions.json) for these exact locations.

## Definitions to inspect

- `scipy:14` — doc/source/tutorial/examples/optimize_global_1.py; retained lines 3390–3448.
- `scipy:47` — doc/source/tutorial/examples/optimize_global_2.py; retained lines 2656–2689.
- `jax:7` — docs/201/jit.md; retained lines 234–902.
- `jax:9` — docs/notebooks/vmapped_log_probs.md; retained lines 929–1185.

Choose the operation actually defined at these locations, then use the workflow to design its scientific test.

## Context to read

- `pymc:6` — docs/source/api/model.rst.
- `pymc:9` — docs/source/api/samplers.rst.
