---
name: sa-bio-transfer-cellular-annotations
description: "Use when you need to evaluate cell labels and models on genuinely new biological samples."
---

# Transfer cellular annotations

## Inputs and scope

Recover the biological question, organism/context, existing evidence, code/data, prior decisions and resource budget. Infer routine defaults and record assumptions; ask only for indispensable intent, access or authorization. Read [the biology scientific contract](references/bio-scientific-contract.md), [shared execution contract](references/research-contract.md) and [method decision card](references/method-decision-card.md). Define the explanation or scientific decision this study could change.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Define reference labels, target tissue/species/assay and intended scope of transfer.
2. Split donors and linked preparations before fitting features, embeddings or classifiers.
3. Inspect reference coverage, out-of-distribution states, uncertain labels and assay differences.
4. Evaluate held-out donor performance, calibration and failure cases against simple baselines.
5. Retain unknown/reject labels and propose independent validation for novel or poorly supported states.

## Checks and failure handling

- Random cell splits can leak donor-specific signatures and overstate generalization to new individuals.
- Verify a tiny supported case before scaling. Declare time, memory, candidate and precision caps; allow at most two diagnosed retries per new configuration within the total budget. Preserve failed, adverse and inconclusive results and record amendments.
- Keep biological and technical replication distinct. Separate source/API correctness, numerical verification, assay validity, association, causal identification and independent mechanistic confirmation.

## Deliverable

A donor-held-out mapping report with uncertainty and unsupported classes. Save actual commands, versions, resources, raw evidence, artifact identities, uncertainty, unresolved alternatives and one next discriminating action.

## Resources

- [Exact task source excerpts](references/source-excerpts.json)
- [Task source reading guide](references/source-notes.md)
- [Biological study record](templates/study-record.json)
- [Mechanism and measurement record](templates/biological-model.json)
