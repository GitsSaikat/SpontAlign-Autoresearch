# Documented scope

compare microbial communities without confusing relative and absolute abundance.

Start with the scientific question and the smallest useful result. Select exact definitions from [the source-use record](source-use.json). For a software operation, read its retained signature, parameters, return values and conventions before writing a call. For analysis, write the actual equations and assumptions, then test a known-answer case. Use context sources for interpretation and provenance records for attribution. Keep the result within the selected definition and the observed evidence.

Read [the bundled definition units](documented-definitions.json) for these exact locations.

## Definitions to inspect

- `phyloseq:8` — vignettes/phyloseq-analysis.Rmd; retained lines 29–556.
- `phyloseq:6` — vignettes/phyloseq-FAQ.Rmd; retained lines 1736–2336.
- `scikit_bio:19` — skbio/stats/composition/_base.py; retained lines 6691–8466.
- `scikit_bio:18` — skbio/stats/composition/_lme.py; retained lines 2395–2773.
- `scipy:6` — doc/source/tutorial/stats/probability_distributions.rst; retained lines 4242–4884.

Choose the operation actually defined at these locations, then use the workflow to design its scientific test.

## Context to read

- `scipy:10` — doc/source/tutorial/stats/hypothesis_tests.rst.
