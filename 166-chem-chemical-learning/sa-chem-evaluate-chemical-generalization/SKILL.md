---
name: sa-chem-evaluate-chemical-generalization
description: "Use when you need to test chemical models on genuinely new compounds and conditions."
---

# Evaluate chemical generalization

## Inputs and scope

Recover the chemical question, system/state definitions, physical conditions, existing evidence, code/data and resource budget. Infer routine defaults and record assumptions; ask only for indispensable intent, access or authorization. Read [the chemistry scientific contract](references/chem-scientific-contract.md), [shared execution contract](references/research-contract.md) and [method decision card](references/method-decision-card.md). Define the explanation or scientific decision this work could change.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Define the intended shift in chemistry, assay, laboratory, time or operating conditions.
2. Keep linked compounds, preparations and source-specific duplicates on the correct side of the split.
3. Freeze model, preprocessing, candidate search and performance/uncertainty metrics before evaluation.
4. Compare calibration and errors by relevant chemical domains and unsupported cases.
5. Report a bounded transfer claim and reserve fresh prospective confirmation for selected discoveries.

## Checks and failure handling

- Held-out rows need not be held-out chemistry; low average error can hide consequential out-of-domain failures.
- Verify a tiny supported case before scaling. Declare time, memory, candidate and precision caps; permit at most two diagnosed retries per new configuration within the total budget. Retain failed, adverse and inconclusive outcomes and protocol amendments.
- Separate chemical identity/conventions, source/API correctness, numerical verification, sampling, physical-model adequacy and independent experimental confirmation. Preserve preparation-level replication and the uncertainty attached to the actual claim.

## Deliverable

A chemical transfer/uncertainty report and prospective validation boundary. Save actual commands, versions, resources, raw evidence, artifact identities, uncertainty, unresolved alternatives and one next discriminating action.

## Resources

- [Exact task source excerpts](references/source-excerpts.json)
- [Task source reading guide](references/source-notes.md)
- [Chemical study record](templates/study-record.json)
- [Chemical model and measurement record](templates/chemical-model.json)
