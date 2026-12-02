# Documented scope

train supported generative models under a declared differential-privacy accounting model.

Start with the scientific question and the smallest useful result. Select exact definitions from [the source-use record](source-use.json). For a software operation, read its retained signature, parameters, return values and conventions before writing a call. For analysis, write the actual equations and assumptions, then test a known-answer case. Use context sources for interpretation and provenance records for attribution. Keep the result within the selected definition and the observed evidence.

Read [the bundled definition units](documented-definitions.json) for these exact locations.

## Definitions to inspect

- `opacus-0006` — opacus/privacy_engine.py; retained lines 700–967.
- `opacus-0010` — tutorials/guide_to_module_validator.ipynb; retained lines 1275–1616.
- `synthcity-0015` — tutorials/tutorial5_differential_privacy.ipynb; retained lines 2117–2297.
- `synthcity-0006` — src/synthcity/metrics/eval_privacy.py; retained lines 874–1001.

Choose the operation actually defined at these locations, then use the workflow to design its scientific test.
