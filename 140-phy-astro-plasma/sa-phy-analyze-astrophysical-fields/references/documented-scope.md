# Documented scope

extract physical observables from mesh and particle simulations.

Start with the scientific question and the smallest useful result. Select exact definitions from [the source-use record](source-use.json). For a software operation, read its retained signature, parameters, return values and conventions before writing a call. For analysis, write the actual equations and assumptions, then test a known-answer case. Use context sources for interpretation and provenance records for attribution. Keep the result within the selected definition and the observed evidence.

Read [the bundled definition units](documented-definitions.json) for these exact locations.

## Definitions to inspect

- `yt:8` — doc/source/analyzing/fields.rst; retained lines 2570–3475.
- `yt:26` — doc/source/cookbook/derived_field.py; retained lines 4544–4589.
- `xarray:17` — doc/user-guide/dask.md; retained lines 2442–2950.
- `astropy:9` — docs/units/constants_versions.rst; retained lines 2972–3020.
- `astropy:34` — docs/modeling/units.rst; retained lines 3021–3257.

Choose the operation actually defined at these locations, then use the workflow to design its scientific test.

## Context to read

- `xarray:14` — doc/internals/zarr-encoding-spec.md.
