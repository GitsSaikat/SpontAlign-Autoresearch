# Documented scope

compare cellular abundance and expression across biological conditions.

Start with the scientific question and the smallest useful result. Select exact definitions from [the source-use record](source-use.json). For a software operation, read its retained signature, parameters, return values and conventions before writing a call. For analysis, write the actual equations and assumptions, then test a known-answer case. Use context sources for interpretation and provenance records for attribution. Keep the result within the selected definition and the observed evidence.

Read [the bundled definition units](documented-definitions.json) for these exact locations.

## Definitions to inspect

- `scvi_tools:9` — docs/user_guide/background/differential_abundance.md; retained lines 158–228.
- `scvi_tools:10` — docs/user_guide/background/differential_expression.md; retained lines 318–549.
- `edgeR:6` — vignettes/pdf/edgeRUsersGuide.pdf; retained lines 32–5738.
- `edgeR:13` — man/glmQLFit.Rd; retained lines 6375–6572.
- `DESeq2:4` — vignettes/DESeq2.Rmd; retained lines 31–3013.
- `DESeq2:8` — man/design.Rd; retained lines 3042–3082.

Choose the operation actually defined at these locations, then use the workflow to design its scientific test.
