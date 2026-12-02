# Documented scope

preserve astronomical coordinate and time semantics.

Start with the scientific question and the smallest useful result. Select exact definitions from [the source-use record](source-use.json). For a software operation, read its retained signature, parameters, return values and conventions before writing a call. For analysis, write the actual equations and assumptions, then test a known-answer case. Use context sources for interpretation and provenance records for attribution. Keep the result within the selected definition and the observed evidence.

Read [the bundled definition units](documented-definitions.json) for these exact locations.

## Definitions to inspect

- `astropy:12` — docs/coordinates/angles.rst; retained lines 3544–3906.
- `sunpy:6` — docs/tutorial/coordinates.rst; retained lines 4154–4310.
- `pint:4` — docs/user/quantity-to.rst; retained lines 49–390.

Choose the operation actually defined at these locations, then use the workflow to design its scientific test.

## Context to read

- `astropy:13` — docs/coordinates/example_gallery_index.rst.
- `sunpy:43` — examples/units_and_coordinates/north_offset_frame.py.
- `pint:10` — docs/dev/pint-convert.rst.
