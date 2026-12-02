# Documented scope

investigate whose outcomes change under an intervention using causal machine learning.

Start with the scientific question and the smallest useful result. Select exact definitions from [the source-use record](source-use.json). For a software operation, read its retained signature, parameters, return values and conventions before writing a call. For analysis, write the actual equations and assumptions, then test a known-answer case. Use context sources for interpretation and provenance records for attribution. Keep the result within the selected definition and the observed evidence.

Read [the bundled definition units](documented-definitions.json) for these exact locations.

## Definitions to inspect

- `econml-0004` — econml/dml/causal_forest.py; retained lines 1031–1642.
- `econml-0005` — econml/dr/_drlearner.py; retained lines 1651–3012.
- `dowhy-0014` — docs/source/user_guide/causal_tasks/estimating_causal_effects/identifying_causal_effect/backdoor.rst; retained lines 1979–2008.
- `dowhy-0010` — docs/source/example_notebooks/identifying_effects_using_id_algorithm.ipynb; retained lines 1254–1451.

Choose the operation actually defined at these locations, then use the workflow to design its scientific test.
