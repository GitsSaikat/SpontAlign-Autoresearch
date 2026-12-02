# Documented scope

interpret accessibility patterns with valid genomic and sample conventions.

Start with the scientific question and the smallest useful result. Select exact definitions from [the source-use record](source-use.json). For a software operation, read its retained signature, parameters, return values and conventions before writing a call. For analysis, write the actual equations and assumptions, then test a known-answer case. Use context sources for interpretation and provenance records for attribution. Keep the result within the selected definition and the observed evidence.

Read [the bundled definition units](documented-definitions.json) for these exact locations.

## Definitions to inspect

- `snapatac2:6` — snapatac2/tools/_integration.py; retained lines 638–730.
- `pysam:5` — pysam/libcalignmentfile.pyi; retained lines 37–278.
- `seurat:13` — man/CCAIntegration.Rd; retained lines 960–1105.
- `seurat:14` — vignettes/integration_rpca.Rmd; retained lines 1279–1474.

Choose the operation actually defined at these locations, then use the workflow to design its scientific test.

## Context to read

- `pysam:10` — pysam/libcvcf.pyi.
