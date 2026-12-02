# Documented scope

simulate evolutionary hypotheses with explicit demographic and mutation conventions.

Start with the scientific question and the smallest useful result. Select exact definitions from [the source-use record](source-use.json). For a software operation, read its retained signature, parameters, return values and conventions before writing a call. For analysis, write the actual equations and assumptions, then test a known-answer case. Use context sources for interpretation and provenance records for attribution. Keep the result within the selected definition and the observed evidence.

Read [the bundled definition units](documented-definitions.json) for these exact locations.

## Definitions to inspect

- `msprime:7` — docs/ancestry.md; retained lines 801–3968.
- `msprime:5` — docs/demography.md; retained lines 5283–7384.
- `tskit:4` — docs/metadata.md; retained lines 37–972.
- `tskit:5` — python/tskit/metadata.py; retained lines 1811–3132.

Choose the operation actually defined at these locations, then use the workflow to design its scientific test.
