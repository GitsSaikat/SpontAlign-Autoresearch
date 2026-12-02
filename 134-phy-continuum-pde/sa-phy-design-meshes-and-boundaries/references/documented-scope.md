# Documented scope

preserve geometry and boundary meaning in discretized physics.

Start with the scientific question and the smallest useful result. Select exact definitions from [the source-use record](source-use.json). For a software operation, read its retained signature, parameters, return values and conventions before writing a call. For analysis, write the actual equations and assumptions, then test a known-answer case. Use context sources for interpretation and provenance records for attribution. Keep the result within the selected definition and the observed evidence.

Read [the bundled definition units](documented-definitions.json) for these exact locations.

## Definitions to inspect

- `gmsh:9` — doc/texinfo/opt_mesh.texi; retained lines 5048–6331.
- `dolfinx:9` — python/demo/demo_scattering-boundary-conditions.py; retained lines 3559–4370.
- `dolfinx:8` — python/dolfinx/mesh.py; retained lines 5335–7423.

Choose the operation actually defined at these locations, then use the workflow to design its scientific test.

## Context to read

- `gmsh:13` — examples/api/tube_boundary_layer.py.
- `mfem:17` — data/star.mesh.
- `mfem:18` — data/periodic-hexagon.mesh.
