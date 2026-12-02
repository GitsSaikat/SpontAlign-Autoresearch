# Documented scope

construct and validate equilibrium or CGE scenarios.

Start with the scientific question and the smallest useful result. Select exact definitions from [the source-use record](source-use.json). For a software operation, read its retained signature, parameters, return values and conventions before writing a call. For analysis, write the actual equations and assumptions, then test a known-answer case. Use context sources for interpretation and provenance records for attribution. Keep the result within the selected definition and the observed evidence.

Read [the bundled definition units](documented-definitions.json) for these exact locations.

## Definitions to inspect

- `gamspy-0002` — README.md; retained lines 59–176.
- `gams-0001` — UG_ModelSolve.html; retained lines 10–921.
- `gams-0004` — S_PATH.html; retained lines 2576–4099.

Choose the operation actually defined at these locations, then use the workflow to design its scientific test.

## Context to read

- `gamspy-0003` — gamspy._container.rst.
- `pyomo-0009` — mpec.rst.
- `pyomo-0014` — df.py.
