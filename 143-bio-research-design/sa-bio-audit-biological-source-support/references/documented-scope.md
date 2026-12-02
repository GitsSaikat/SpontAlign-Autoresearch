# Documented scope

select documented biological methods without overstating archive coverage.

Start with the scientific question and the smallest useful result. Select exact definitions from [the source-use record](source-use.json). For a software operation, read its retained signature, parameters, return values and conventions before writing a call. For analysis, write the actual equations and assumptions, then test a known-answer case. Use context sources for interpretation and provenance records for attribution. Keep the result within the selected definition and the observed evidence.

Read [the bundled definition units](documented-definitions.json) for these exact locations.

## Definitions to inspect

- `tskit:4` — docs/metadata.md; retained lines 37–972.
- `cyvcf2:2` — README.md; retained lines 266–493.
- `cyvcf2:5` — cyvcf2/tests/test_writer.py; retained lines 147–265.

Choose the operation actually defined at these locations, then use the workflow to design its scientific test.

## Context to read

- `mudata:3` — README.md.
- `tskit:6` — python/tskit/metadata_schema.schema.json.
