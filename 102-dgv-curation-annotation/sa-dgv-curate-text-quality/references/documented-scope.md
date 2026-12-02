# Documented scope

filter text corpora while preserving task-relevant diversity.

Start with the scientific question and the smallest useful result. Select exact definitions from [the source-use record](source-use.json). For a software operation, read its retained signature, parameters, return values and conventions before writing a call. For analysis, write the actual equations and assumptions, then test a known-answer case. Use context sources for interpretation and provenance records for attribution. Keep the result within the selected definition and the observed evidence.

Read [the bundled definition units](documented-definitions.json) for these exact locations.

## Definitions to inspect

- `datatrove-0011` — src/datatrove/pipeline/readers/csv.py; retained lines 1711–1945.
- `nemo_curator-0015` — tutorials/text/distributed-data-classification/multilingual-domain-classification.ipynb; retained lines 2157–2491.
- `nemo_curator-0009` — tutorials/math/2_text_preprocess.py; retained lines 1443–1599.
- `evidently-0003` — examples/cookbook/descriptors.ipynb; retained lines 481–1079.
- `evidently-0009` — src/evidently/descriptors/text_match.py; retained lines 1749–1874.

Choose the operation actually defined at these locations, then use the workflow to design its scientific test.

## Context to read

- `datatrove-0005` — examples/filter_hf_dataset.py.
