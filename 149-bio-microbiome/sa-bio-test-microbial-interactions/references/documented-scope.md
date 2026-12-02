# Documented scope

develop testable ecological explanations from microbial associations.

Start with the scientific question and the smallest useful result. Select exact definitions from [the source-use record](source-use.json). For a software operation, read its retained signature, parameters, return values and conventions before writing a call. For analysis, write the actual equations and assumptions, then test a known-answer case. Use context sources for interpretation and provenance records for attribution. Keep the result within the selected definition and the observed evidence.

Read [the bundled definition units](documented-definitions.json) for these exact locations.

## Definitions to inspect

- `scikit_bio:18` — skbio/stats/composition/_lme.py; retained lines 2395–2773.
- `scikit_bio:19` — skbio/stats/composition/_base.py; retained lines 6691–8466.
- `phyloseq:6` — vignettes/phyloseq-FAQ.Rmd; retained lines 1736–2336.

Choose the operation actually defined at these locations, then use the workflow to design its scientific test.

## Context to read

- `phyloseq:9` — vignettes/phyloseq-mixture-models.Rmd.
- `pysb:10` — doc/modules/modeltests.rst.
- `pysb:8` — doc/examples/mymodel0.py.
