# Documented scope

estimate functional activity proxies from omics measurements.

Start with the scientific question and the smallest useful result. Select exact definitions from [the source-use record](source-use.json). For a software operation, read its retained signature, parameters, return values and conventions before writing a call. For analysis, write the actual equations and assumptions, then test a known-answer case. Use context sources for interpretation and provenance records for attribution. Keep the result within the selected definition and the observed evidence.

Read [the bundled definition units](documented-definitions.json) for these exact locations.

## Definitions to inspect

- `decoupler:6` — src/decoupler/_skills/data/references/resources.md; retained lines 46–137.
- `decoupler:5` — src/decoupler/op/_resource.py; retained lines 471–586.
- `clusterProfiler:11` — man/GSEA.Rd; retained lines 121–205.
- `gseapy:8` — docs/gseapy_example.ipynb; retained lines 364–2059.
- `gseapy:7` — docs/gseapy_tutorial.rst; retained lines 2060–2463.

Choose the operation actually defined at these locations, then use the workflow to design its scientific test.

## Context to read

- `clusterProfiler:4` — vignettes/clusterProfiler.qmd.
