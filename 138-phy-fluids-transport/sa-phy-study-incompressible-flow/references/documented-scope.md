# Documented scope

investigate viscous flow under controlled pressure and boundary treatment.

Start with the scientific question and the smallest useful result. Select exact definitions from [the source-use record](source-use.json). For a software operation, read its retained signature, parameters, return values and conventions before writing a call. For analysis, write the actual equations and assumptions, then test a known-answer case. Use context sources for interpretation and provenance records for attribution. Keep the result within the selected definition and the observed evidence.

Read [the bundled definition units](documented-definitions.json) for these exact locations.

## Definitions to inspect

- `openfoam:23` — src/functionObjects/field/pressure/pressure.C; retained lines 2875–3149.
- `dolfinx:6` — python/demo/demo_stokes.py; retained lines 2737–3558.
- `dolfinx:7` — python/demo/demo_cahn-hilliard.py; retained lines 928–1302.

Choose the operation actually defined at these locations, then use the workflow to design its scientific test.

## Context to read

- `openfoam:24` — src/motionSolvers/velocity/velocityMotionSolver.C.
