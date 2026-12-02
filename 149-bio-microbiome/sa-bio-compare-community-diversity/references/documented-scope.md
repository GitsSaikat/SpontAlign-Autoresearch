# Documented scope

test ecological diversity with valid sampling and dependence assumptions.

Start with the scientific question and the smallest useful result. Select exact definitions from [the source-use record](source-use.json). For a software operation, read its retained signature, parameters, return values and conventions before writing a call. For analysis, write the actual equations and assumptions, then test a known-answer case. Use context sources for interpretation and provenance records for attribution. Keep the result within the selected definition and the observed evidence.

Read [the bundled definition units](documented-definitions.json) for these exact locations.

## Definitions to inspect

- `scikit_bio:17` — skbio/diversity/_phylogenetic.pyx; retained lines 854–1086.
- `phyloseq:6` — vignettes/phyloseq-FAQ.Rmd; retained lines 1736–2336.
- `phyloseq:8` — vignettes/phyloseq-analysis.Rmd; retained lines 29–556.

Choose the operation actually defined at these locations, then use the workflow to design its scientific test.

## Context to read

- `scikit_bio:8` — doc/source/diversity.rst.
