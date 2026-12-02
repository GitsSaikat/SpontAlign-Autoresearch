---
name: sa-bio-model-single-cell-variation
description: "Use when you need to separate technical sampling from cellular and donor variation."
---

# Model single-cell variation

## Inputs and scope

Recover the biological question, organism/context, existing evidence, code/data, prior decisions and resource budget. Infer routine defaults and record assumptions; ask only for indispensable intent, access or authorization. Read [the biology scientific contract](references/bio-scientific-contract.md), [shared execution contract](references/research-contract.md) and [method decision card](references/method-decision-card.md). Define the explanation or scientific decision this study could change.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Define the cell-level observation process, donor hierarchy and scientific target.
2. Choose count normalization or a generative likelihood compatible with raw inputs and covariates.
3. Select variable features within the proper development split and inspect dependence on depth and batch.
4. Compare representations against controls, predictive checks and preserved biological contrasts.
5. Report what variation the model removes, preserves or cannot identify.

## Checks and failure handling

- A latent representation can encode batch or library depth. Fitting transformations on held-out donors leaks evaluation information.
- Verify a tiny supported case before scaling. Declare time, memory, candidate and precision caps; allow at most two diagnosed retries per new configuration within the total budget. Preserve failed, adverse and inconclusive results and record amendments.
- Keep biological and technical replication distinct. Separate source/API correctness, numerical verification, assay validity, association, causal identification and independent mechanistic confirmation.

## Deliverable

A variation model, diagnostics and a documented representation contract. Save actual commands, versions, resources, raw evidence, artifact identities, uncertainty, unresolved alternatives and one next discriminating action.

## Resources

- [Exact task source excerpts](references/source-excerpts.json)
- [Task source reading guide](references/source-notes.md)
- [Biological study record](templates/study-record.json)
- [Mechanism and measurement record](templates/biological-model.json)
