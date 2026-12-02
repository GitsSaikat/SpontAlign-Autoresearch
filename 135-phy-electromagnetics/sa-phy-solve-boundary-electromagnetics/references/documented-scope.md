# Documented scope

study scattering or electrostatics with boundary-element methods.

Start with the scientific question and the smallest useful result. Select exact definitions from [the source-use record](source-use.json). For a software operation, read its retained signature, parameters, return values and conventions before writing a call. For analysis, write the actual equations and assumptions, then test a known-answer case. Use context sources for interpretation and provenance records for attribution. Keep the result within the selected definition and the observed evidence.

Read [the bundled definition units](documented-definitions.json) for these exact locations.

## Definitions to inspect

- `scuff_em:40` — doc/docs/examples/MieScattering/MieScattering.md; retained lines 2947–3127.
- `scuff_em:11` — doc/docs/examples/MieScattering/Sphere.geo; retained lines 1039–1108.
- `gmsh:9` — doc/texinfo/opt_mesh.texi; retained lines 5048–6331.

Choose the operation actually defined at these locations, then use the workflow to design its scientific test.

## Context to read

- `gmsh:12` — examples/api/mesh_quality.py.
