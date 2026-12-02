# Documented scope

distinguish microbial signal from sampling and laboratory contamination.

Start with the scientific question and the smallest useful result. Select exact definitions from [the source-use record](source-use.json). For a software operation, read its retained signature, parameters, return values and conventions before writing a call. For analysis, write the actual equations and assumptions, then test a known-answer case. Use context sources for interpretation and provenance records for attribution. Keep the result within the selected definition and the observed evidence.

Read [the bundled definition units](documented-definitions.json) for these exact locations.

## Definitions to inspect

- `phyloseq:17` — man/filterfun_sample.Rd; retained lines 669–714.
- `phyloseq:16` — man/sample_sums.Rd; retained lines 629–668.
- `dada2:16` — man/mergeSequenceTables.Rd; retained lines 757–833.
- `dada2:12` — man/dada.Rd; retained lines 1292–1429.
- `pandas:21` — doc/source/user_guide/groupby.rst; retained lines 10499–12255.
- `pandas:17` — doc/source/user_guide/missing_data.rst; retained lines 7867–8630.

Choose the operation actually defined at these locations, then use the workflow to design its scientific test.
