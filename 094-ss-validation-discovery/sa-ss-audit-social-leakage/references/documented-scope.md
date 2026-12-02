# Documented scope

prevent shared-source and future-information leakage in AI social research.

Start with the scientific question and the smallest useful result. Select exact definitions from [the source-use record](source-use.json). For a software operation, read its retained signature, parameters, return values and conventions before writing a call. For analysis, write the actual equations and assumptions, then test a known-answer case. Use context sources for interpretation and provenance records for attribution. Keep the result within the selected definition and the observed evidence.

Read [the bundled definition units](documented-definitions.json) for these exact locations.

## Definitions to inspect

- `targets-0008` — man/tar_target.Rd; retained lines 1318–1837.
- `targets-0004` — man/tar_group.Rd; retained lines 165–262.
- `econml-0002` — doc/spec/estimation/dml.rst; retained lines 93–849.
- `econml-0004` — econml/dml/causal_forest.py; retained lines 1031–1642.
- `quanteda.textmodels-0005` — man/textmodel_wordfish.Rd; retained lines 357–599.
- `quanteda.textmodels-0004` — man/textmodel_nb.Rd; retained lines 212–347.

Choose the operation actually defined at these locations, then use the workflow to design its scientific test.
