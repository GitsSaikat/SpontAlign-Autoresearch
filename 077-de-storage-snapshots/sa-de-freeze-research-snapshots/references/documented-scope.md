# Documented scope

create identifiable dataset versions that can be replayed without consulting mutable latest state.

Start with the scientific question and the smallest useful result. Select exact definitions from [the source-use record](source-use.json). For a software operation, read its retained signature, parameters, return values and conventions before writing a call. For analysis, write the actual equations and assumptions, then test a known-answer case. Use context sources for interpretation and provenance records for attribution. Keep the result within the selected definition and the observed evidence.

Read [the bundled definition units](documented-definitions.json) for these exact locations.

## Definitions to inspect

- `pyiceberg-0003` — pyiceberg/table/update/schema.py; retained lines 3392–3528.
- `fsspec-0001` — docs/source/features.rst; retained lines 21–493.

Choose the operation actually defined at these locations, then use the workflow to design its scientific test.

## Context to read

- `delta_rs-0002` — docs/api/schema.md.
