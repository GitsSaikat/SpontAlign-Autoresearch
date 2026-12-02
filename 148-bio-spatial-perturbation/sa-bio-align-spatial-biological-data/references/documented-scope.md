# Documented scope

preserve physical correspondence across tissue images and molecular measurements.

Start with the scientific question and the smallest useful result. Select exact definitions from [the source-use record](source-use.json). For a software operation, read its retained signature, parameters, return values and conventions before writing a call. For analysis, write the actual equations and assumptions, then test a known-answer case. Use context sources for interpretation and provenance records for attribution. Keep the result within the selected definition and the observed evidence.

Read [the bundled definition units](documented-definitions.json) for these exact locations.

## Definitions to inspect

- `spatialdata:8` — src/spatialdata/transformations/ngff/ngff_coordinate_system.py; retained lines 2322–2645.
- `squidpy:8` — src/squidpy/experimental/pl/_qc_image.py; retained lines 1480–1682.

Choose the operation actually defined at these locations, then use the workflow to design its scientific test.

## Context to read

- `spatialdata:9` — docs/api/transformations.md.
