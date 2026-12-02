# Documented scope

test biological sequence similarities without overstating function.

Start with the scientific question and the smallest useful result. Select exact definitions from [the source-use record](source-use.json). For a software operation, read its retained signature, parameters, return values and conventions before writing a call. For analysis, write the actual equations and assumptions, then test a known-answer case. Use context sources for interpretation and provenance records for attribution. Keep the result within the selected definition and the observed evidence.

Read [the bundled definition units](documented-definitions.json) for these exact locations.

## Definitions to inspect

- `biopython:28` — Doc/Tutorial/chapter_seq_objects.rst; retained lines 7769–8802.
- `biopython:26` — Doc/Tutorial/chapter_seq_annot.rst; retained lines 2281–3491.
- `Biostrings:6` — vignettes/MultipleAlignments.Rmd; retained lines 2076–2383.
- `scikit_bio:25` — skbio/sequence/_grammared_sequence.py; retained lines 5427–6690.

Choose the operation actually defined at these locations, then use the workflow to design its scientific test.

## Context to read

- `Biostrings:7` — vignettes/PairwiseAlignments.Rnw.
- `scikit_bio:5` — doc/source/sequence.rst.
