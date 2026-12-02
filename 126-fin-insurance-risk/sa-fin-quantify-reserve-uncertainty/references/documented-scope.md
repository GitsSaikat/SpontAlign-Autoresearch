# Documented scope

separate process, parameter and model uncertainty in reserves.

Start with the scientific question and the smallest useful result. Select exact definitions from [the source-use record](source-use.json). For a software operation, read its retained signature, parameters, return values and conventions before writing a call. For analysis, write the actual equations and assumptions, then test a known-answer case. Use context sources for interpretation and provenance records for attribution. Keep the result within the selected definition and the observed evidence.

Read [the bundled definition units](documented-definitions.json) for these exact locations.

## Definitions to inspect

- `chainladder_python:20` — docs/gallery/plot_bootstrap_comparison.ipynb; retained lines 8659–8719.
- `chainladder_python:17` — chainladder/methods/mack.py; retained lines 7968–8485.
- `actuar:2` — inst/doc/distributions.Rnw; retained lines 112–2108.
- `actuar:3` — inst/doc/distributions.pdf; retained lines 2121–3302.

Choose the operation actually defined at these locations, then use the workflow to design its scientific test.
