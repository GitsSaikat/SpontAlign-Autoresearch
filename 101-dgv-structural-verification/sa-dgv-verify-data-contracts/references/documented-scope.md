# Documented scope

turn scientific data requirements into auditable checks.

Start with the scientific question and the smallest useful result. Select exact definitions from [the source-use record](source-use.json). For a software operation, read its retained signature, parameters, return values and conventions before writing a call. For analysis, write the actual equations and assumptions, then test a known-answer case. Use context sources for interpretation and provenance records for attribution. Keep the result within the selected definition and the observed evidence.

Read [the bundled definition units](documented-definitions.json) for these exact locations.

## Definitions to inspect

- `pandera-0003` — docs/source/checks.md; retained lines 213–524.
- `pandera-0005` — docs/source/dataframe_schemas.md; retained lines 1486–2356.
- `great_expectations-0014` — docs/docusaurus/docs/core/run_validations/run_a_validation_definition.md; retained lines 962–1037.
- `great_expectations-0015` — docs/docusaurus/docs/core/trigger_actions_based_on_results/run_a_checkpoint.md; retained lines 1047–1137.
- `jsonschema-0005` — docs/referencing.rst; retained lines 664–1053.

Choose the operation actually defined at these locations, then use the workflow to design its scientific test.

## Context to read

- `jsonschema-0006` — docs/validate.rst.
