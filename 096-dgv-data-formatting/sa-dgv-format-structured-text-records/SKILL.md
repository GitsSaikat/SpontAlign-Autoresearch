---
name: sa-dgv-format-structured-text-records
description: "Use when you need to define and validate structured records from text and LLM output."
---

# Format structured text and JSON records

## Inputs and scope

Start from the research question and available data, code and prior decisions. Recover intended use, units, source identities and authorized resources. Infer routine defaults and record them; ask only for indispensable missing intent or access. Read [the scientific contract](references/dgv-scientific-contract.md) and [shared execution contract](references/research-contract.md).

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Define field meanings, required versus optional values and allowed nested records.
2. Choose strict parsing, explicit unions and additional-field behavior for the target interchange format.
3. Validate structure and cross-field rules using documented validators.
4. Retain original generated text, parsing errors and any repair as separate versions.
5. Export deterministic valid records and assess content grounding separately from schema conformance.

## Checks and failure handling

- A schema-valid answer can contain unsupported facts; every repair must retain the original and its provenance.
- Preserve original observations, rejected hypotheses, failed candidates and inconclusive results. Diagnose discrepancies within the declared budget and record every scientific or procedural amendment.
- Verify selected documented operations on a tiny case before scale-up. Distinguish source inspection, structural checks, synthetic tests, API execution and independent empirical confirmation.

## Deliverable

A record schema, parser/validator contract, error records and traceable formatted outputs. Include the scientific decision, actual evidence status, artifact identities and next discriminating action.

## Resources

- [Exact task source excerpts](references/source-excerpts.json)
- [Source reading guide](references/source-notes.md)
- [Scientific study record](templates/study-record.json)
- [Formatting and round-trip contract](templates/format-contract.json)
