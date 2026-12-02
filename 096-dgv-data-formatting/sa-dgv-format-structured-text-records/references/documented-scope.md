# Documented scope

define and validate structured records from text and LLM output.

Start with the scientific question and the smallest useful result. Select exact definitions from [the source-use record](source-use.json). For a software operation, read its retained signature, parameters, return values and conventions before writing a call. For analysis, write the actual equations and assumptions, then test a known-answer case. Use context sources for interpretation and provenance records for attribution. Keep the result within the selected definition and the observed evidence.

Read [the bundled definition units](documented-definitions.json) for these exact locations.

## Definitions to inspect

- `pydantic-0007` — docs/concepts/models.md; retained lines 472–2323.
- `pydantic-0010` — docs/concepts/unions.md; retained lines 3502–4123.

Choose the operation actually defined at these locations, then use the workflow to design its scientific test.

## Context to read

- `jsonschema-0004` — docs/errors.rst.
- `jsonschema-0006` — docs/validate.rst.
