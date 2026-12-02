---
name: sa-dgv-format-training-and-evaluation-data
description: "Use when you need to prepare task-specific text and table records with protected evaluation identities."
---

# Format training and evaluation corpora

## Inputs and scope

Start from the research question and available data, code and prior decisions. Recover intended use, units, source identities and authorized resources. Infer routine defaults and record them; ask only for indispensable missing intent or access. Read [the scientific contract](references/dgv-scientific-contract.md) and [shared execution contract](references/research-contract.md).

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Declare task units, input/target roles, split ownership and provenance fields.
2. Map instruction, dialogue, preference or tabular examples into an explicit task schema.
3. Apply documented chat templates and delimiters consistently, preserving role and target boundaries.
4. Check truncation, empty targets, duplicated examples and cross-split source overlap.
5. Save versioned formatted records and verify downstream loading on a tiny batch before training.

## Checks and failure handling

- Prompt formatting, assistant masks and label boundaries affect the task; preserve them as experimental settings rather than cosmetic changes.
- Preserve original observations, rejected hypotheses, failed candidates and inconclusive results. Diagnose discrepancies within the declared budget and record every scientific or procedural amendment.
- Verify selected documented operations on a tiny case before scale-up. Distinguish source inspection, structural checks, synthetic tests, API execution and independent empirical confirmation.

## Deliverable

A task-specific format specification, sample records, split audit and loader smoke record. Include the scientific decision, actual evidence status, artifact identities and next discriminating action.

## Resources

- [Exact task source excerpts](references/source-excerpts.json)
- [Source reading guide](references/source-notes.md)
- [Scientific study record](templates/study-record.json)
- [Formatting and round-trip contract](templates/format-contract.json)
