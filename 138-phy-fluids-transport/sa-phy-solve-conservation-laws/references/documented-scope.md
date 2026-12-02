# Documented scope

study wave and flux dynamics with verified conservation.

Start with the scientific question and the smallest useful result. Select exact definitions from [the source-use record](source-use.json). For a software operation, read its retained signature, parameters, return values and conventions before writing a call. For analysis, write the actual equations and assumptions, then test a known-answer case. Use context sources for interpretation and provenance records for attribution. Keep the result within the selected definition and the observed evidence.

Read [the bundled definition units](documented-definitions.json) for these exact locations.

## Definitions to inspect

- `clawpack:7` — doc/riemann.rst; retained lines 487–740.
- `openfoam:46` — /openfoam/user-guide-v13/derived-boundary-conditions; retained lines 4872–5461.

Choose the operation actually defined at these locations, then use the workflow to design its scientific test.

## Context to read

- `clawpack:8` — doc/pyclaw/evolve/limiters.rst.
- `openfoam:42` — /openfoam/user-guide-v13/boundary-conditions.
