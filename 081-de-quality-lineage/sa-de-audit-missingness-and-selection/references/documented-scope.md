# Documented scope

determine how ingestion validation and filtering change the represented research population.

Start with the scientific question and the smallest useful result. Select exact definitions from [the source-use record](source-use.json). For a software operation, read its retained signature, parameters, return values and conventions before writing a call. For analysis, write the actual equations and assumptions, then test a known-answer case. Use context sources for interpretation and provenance records for attribution. Keep the result within the selected definition and the observed evidence.

Read [the bundled definition units](documented-definitions.json) for these exact locations.

## Definitions to inspect

- `pandas-0002` — doc/source/user_guide/groupby.rst; retained lines 140–1889.
- `pandera-0001` — docs/source/checks.md; retained lines 21–335.
- `great_expectations-0005` — docs/docusaurus/docs/core/run_validations/run_a_validation_definition.md; retained lines 302–380.

Choose the operation actually defined at these locations, then use the workflow to design its scientific test.
