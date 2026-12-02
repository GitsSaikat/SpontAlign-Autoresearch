# Documented scope

study physical parameter uncertainty with explicit priors and validated sampling.

Start with the scientific question and the smallest useful result. Select exact definitions from [the source-use record](source-use.json). For a software operation, read its retained signature, parameters, return values and conventions before writing a call. For analysis, write the actual equations and assumptions, then test a known-answer case. Use context sources for interpretation and provenance records for attribution. Keep the result within the selected definition and the observed evidence.

Read [the bundled definition units](documented-definitions.json) for these exact locations.

## Definitions to inspect

- `pymc:54` — examples/samplers/SMC-ABC_Lotka-Volterra_example.myst.md; retained lines 1936–2177.
- `emcee:4` — src/emcee/ensemble.py; retained lines 170–892.

Choose the operation actually defined at these locations, then use the workflow to design its scientific test.

## Context to read

- `pymc:9` — docs/source/api/samplers.rst.
- `emcee:6` — docs/user/autocorr.rst.
