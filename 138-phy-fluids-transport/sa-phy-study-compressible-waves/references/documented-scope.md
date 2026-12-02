# Documented scope

investigate compressible flow and wave mechanisms.

Start with the scientific question and the smallest useful result. Select exact definitions from [the source-use record](source-use.json). For a software operation, read its retained signature, parameters, return values and conventions before writing a call. For analysis, write the actual equations and assumptions, then test a known-answer case. Use context sources for interpretation and provenance records for attribution. Keep the result within the selected definition and the observed evidence.

Read [the bundled definition units](documented-definitions.json) for these exact locations.

## Definitions to inspect

- `clawpack:7` — doc/riemann.rst; retained lines 487–740.
- `clawpack:9` — doc/sphere_source.rst; retained lines 823–869.
- `openfoam:11` — tutorials/incompressibleFluid/cavity/constant/momentumTransport; retained lines 703–739.
- `openfoam:13` — tutorials/incompressibleFluid/cavity/system/blockMeshDict; retained lines 740–816.

Choose the operation actually defined at these locations, then use the workflow to design its scientific test.
