# Documented scope

construct valid genotype summaries from variant files.

Start with the scientific question and the smallest useful result. Select exact definitions from [the source-use record](source-use.json). For a software operation, read its retained signature, parameters, return values and conventions before writing a call. For analysis, write the actual equations and assumptions, then test a known-answer case. Use context sources for interpretation and provenance records for attribution. Keep the result within the selected definition and the observed evidence.

Read [the bundled definition units](documented-definitions.json) for these exact locations.

## Definitions to inspect

- `cyvcf2:5` — cyvcf2/tests/test_writer.py; retained lines 147–265.
- `cyvcf2:2` — README.md; retained lines 266–493.
- `pysam:7` — pysam/Pileup.py; retained lines 854–1145.
- `pysam:5` — pysam/libcalignmentfile.pyi; retained lines 37–278.
- `numpy:8` — doc/source/user/basics.broadcasting.rst; retained lines 76–399.
- `numpy:13` — doc/source/reference/random/legacy.rst; retained lines 400–601.

Choose the operation actually defined at these locations, then use the workflow to design its scientific test.
