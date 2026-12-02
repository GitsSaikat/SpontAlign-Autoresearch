# Documented scope

prevent reference and interval errors in genomic comparisons.

Start with the scientific question and the smallest useful result. Select exact definitions from [the source-use record](source-use.json). For a software operation, read its retained signature, parameters, return values and conventions before writing a call. For analysis, write the actual equations and assumptions, then test a known-answer case. Use context sources for interpretation and provenance records for attribution. Keep the result within the selected definition and the observed evidence.

Read [the bundled definition units](documented-definitions.json) for these exact locations.

## Definitions to inspect

- `pysam:7` — pysam/Pileup.py; retained lines 854–1145.
- `pysam:5` — pysam/libcalignmentfile.pyi; retained lines 37–278.
- `Biostrings:26` — man/XStringSet-class.Rd; retained lines 3145–3638.
- `Biostrings:19` — man/matchPWM.Rd; retained lines 1317–1537.
- `biopython:28` — Doc/Tutorial/chapter_seq_objects.rst; retained lines 7769–8802.
- `biopython:26` — Doc/Tutorial/chapter_seq_annot.rst; retained lines 2281–3491.

Choose the operation actually defined at these locations, then use the workflow to design its scientific test.
