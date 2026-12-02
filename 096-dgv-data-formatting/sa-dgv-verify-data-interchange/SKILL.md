---
name: sa-dgv-verify-data-interchange
description: "Use when you need to test whether serialization preserves the research data contract."
---

# Verify CSV, JSONL, Parquet and Arrow interchange

## Inputs and scope

Start from the research question and available data, code and prior decisions. Recover intended use, units, source identities and authorized resources. Infer routine defaults and record them; ask only for indispensable missing intent or access. Read [the scientific contract](references/dgv-scientific-contract.md) and [shared execution contract](references/research-contract.md).

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Select a format based on type preservation, size, streaming and consumer needs.
2. Declare CSV delimiters/encoding/missing markers or nested JSON/Arrow schemas explicitly.
3. Write/read small cases with identifiers, Unicode, decimals, timestamps, categories and nulls.
4. Compare semantic values and schema rather than relying on byte identity across formats.
5. Freeze compatible writer/reader settings and include a conversion manifest with the dataset.

## Checks and failure handling

- CSV text has no intrinsic dtype or null semantics; consumers need the accompanying schema and parsing rules.
- Preserve original observations, rejected hypotheses, failed candidates and inconclusive results. Diagnose discrepancies within the declared budget and record every scientific or procedural amendment.
- Verify selected documented operations on a tiny case before scale-up. Distinguish source inspection, structural checks, synthetic tests, API execution and independent empirical confirmation.

## Deliverable

A tested interchange recipe, round-trip comparison and portable data package. Include the scientific decision, actual evidence status, artifact identities and next discriminating action.

## Resources

- [Exact task source excerpts](references/source-excerpts.json)
- [Source reading guide](references/source-notes.md)
- [Scientific study record](templates/study-record.json)
- [Formatting and round-trip contract](templates/format-contract.json)
