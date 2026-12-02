---
name: sa-dgv-verify-independent-data-references
description: "Use when you need to check data results against transparent independent calculations."
---

# Verify independent data-analysis references

## Inputs and scope

Start from the research question and available data, code and prior decisions. Recover intended use, units, source identities and authorized resources. Infer routine defaults and record them; ask only for indispensable missing intent or access. Read [the scientific contract](references/dgv-scientific-contract.md) and [shared execution contract](references/research-contract.md).

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Choose tiny cases with known values, relationships, sequence boundaries or generated targets.
2. Compute references by hand, enumeration or an independent implementation.
3. Compare the selected operation on identical inputs and reconcile conventions.
4. Test missing values, tied times, key duplication, extreme values and Unicode cases as applicable.
5. Preserve discrepancies and verified regression examples before scaling the study.

## Checks and failure handling

- Two wrappers over the same algorithm provide weaker independence than a separately derived reference.
- Preserve original observations, rejected hypotheses, failed candidates and inconclusive results. Diagnose discrepancies within the declared budget and record every scientific or procedural amendment.
- Verify selected documented operations on a tiny case before scale-up. Distinguish source inspection, structural checks, synthetic tests, API execution and independent empirical confirmation.

## Deliverable

A reference-case set, reconciliation log and verified operation record. Include the scientific decision, actual evidence status, artifact identities and next discriminating action.

## Resources

- [Exact task source excerpts](references/source-excerpts.json)
- [Source reading guide](references/source-notes.md)
- [Scientific study record](templates/study-record.json)
