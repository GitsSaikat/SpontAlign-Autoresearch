# Documented scope

learn synthetic tables under an explicit scientific-use contract.

Start with the scientific question and the smallest useful result. Select exact definitions from [the source-use record](source-use.json). For a software operation, read its retained signature, parameters, return values and conventions before writing a call. For analysis, write the actual equations and assumptions, then test a known-answer case. Use context sources for interpretation and provenance records for attribution. Keep the result within the selected definition and the observed evidence.

Read [the bundled definition units](documented-definitions.json) for these exact locations.

## Definitions to inspect

- `ctgan-0003` — ctgan/data_sampler.py; retained lines 316–360.
- `ctgan-0006` — ctgan/synthesizers/ctgan.py; retained lines 482–657.
- `copulas-0005` — copulas/univariate/base.py; retained lines 642–1173.
- `copulas-0004` — copulas/multivariate/vine.py; retained lines 474–632.
- `synthcity-0006` — src/synthcity/metrics/eval_privacy.py; retained lines 874–1001.
- `synthcity-0015` — tutorials/tutorial5_differential_privacy.ipynb; retained lines 2117–2297.

Choose the operation actually defined at these locations, then use the workflow to design its scientific test.
