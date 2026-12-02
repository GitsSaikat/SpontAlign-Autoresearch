# Documented scope

investigate solar measurements with calibration and geometry context.

Start with the scientific question and the smallest useful result. Select exact definitions from [the source-use record](source-use.json). For a software operation, read its retained signature, parameters, return values and conventions before writing a call. For analysis, write the actual equations and assumptions, then test a known-answer case. Use context sources for interpretation and provenance records for attribution. Keep the result within the selected definition and the observed evidence.

Read [the bundled definition units](documented-definitions.json) for these exact locations.

## Definitions to inspect

- `sunpy:45` — examples/units_and_coordinates/radec_to_hpc_map.py; retained lines 5069–5250.
- `astropy:12` — docs/coordinates/angles.rst; retained lines 3544–3906.

Choose the operation actually defined at these locations, then use the workflow to design its scientific test.

## Context to read

- `sunpy:42` — examples/units_and_coordinates/map_slit_extraction.py.
- `astropy:13` — docs/coordinates/example_gallery_index.rst.
