---
name: sa-dgv-verify-cross-field-consistency
description: "Use when you need to check that linked values and records obey declared domain relationships."
---

# Verify cross-field and relational consistency

## Inputs and scope

Start from the research question and available data, code and prior decisions. Recover intended use, units, source identities and authorized resources. Infer routine defaults and record them; ask only for indispensable missing intent or access. Read [the scientific contract](references/dgv-scientific-contract.md) and [shared execution contract](references/research-contract.md).

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Define arithmetic, temporal, conditional and relational invariants.
2. Specify behavior for missing values, exceptions and applicable record universes.
3. Test independent small cases for sums, orderings, keys and conditional requirements.
4. Run supported cross-field/SQL checks and inspect unexpected failures before repair.
5. Preserve accepted exceptions with reasons and compare any repaired dataset to the original.

## Checks and failure handling

- A domain rule may have genuine exceptions; distinguish a scientific exception from a formatting or generation defect.
- Preserve original observations, rejected hypotheses, failed candidates and inconclusive results. Diagnose discrepancies within the declared budget and record every scientific or procedural amendment.
- Verify selected documented operations on a tiny case before scale-up. Distinguish source inspection, structural checks, synthetic tests, API execution and independent empirical confirmation.

## Deliverable

A consistency-rule inventory, checked examples and traceable failure/exception records. Include the scientific decision, actual evidence status, artifact identities and next discriminating action.

## Resources

- [Exact task source excerpts](references/source-excerpts.json)
- [Source reading guide](references/source-notes.md)
- [Scientific study record](templates/study-record.json)
