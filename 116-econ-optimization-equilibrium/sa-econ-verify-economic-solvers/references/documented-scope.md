# Documented scope

check optimization and equilibrium calculations before interpretation.

Start with the scientific question and the smallest useful result. Select exact definitions from [the source-use record](source-use.json). For a software operation, read its retained signature, parameters, return values and conventions before writing a call. For analysis, write the actual equations and assumptions, then test a known-answer case. Use context sources for interpretation and provenance records for attribution. Keep the result within the selected definition and the observed evidence.

Read [the bundled definition units](documented-definitions.json) for these exact locations.

## Definitions to inspect

- `pyomo-0012` — DietProblem.pdf; retained lines 1681–1880.
- `jump-0007` — solutions.md; retained lines 1983–2871.
- `gams-0004` — S_PATH.html; retained lines 2576–4099.
- `gams-0002` — UG_LanguageFeatures.html; retained lines 928–1854.

Choose the operation actually defined at these locations, then use the workflow to design its scientific test.

## Context to read

- `pyomo-0013` — suffixes.py.
- `jump-0008` — dualization.jl.
