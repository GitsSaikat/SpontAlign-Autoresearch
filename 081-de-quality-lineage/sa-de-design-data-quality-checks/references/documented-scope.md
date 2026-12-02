# Documented scope

translate scientific assumptions into meaningful data validation gates.

Start with the scientific question and the smallest useful result. Select exact definitions from [the source-use record](source-use.json). For a software operation, read its retained signature, parameters, return values and conventions before writing a call. For analysis, write the actual equations and assumptions, then test a known-answer case. Use context sources for interpretation and provenance records for attribution. Keep the result within the selected definition and the observed evidence.

Read [the bundled definition units](documented-definitions.json) for these exact locations.

## Definitions to inspect

- `pandera-0001` — docs/source/checks.md; retained lines 21–335.
- `great_expectations-0007` — great_expectations/core/expectation_validation_result.py; retained lines 486–666.

Choose the operation actually defined at these locations, then use the workflow to design its scientific test.

## Context to read

- `dagster-0001` — docs/docs/dagster-basics-tutorial/4-asset-checks.md.
