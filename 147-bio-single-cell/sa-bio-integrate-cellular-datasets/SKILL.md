---
name: sa-bio-integrate-cellular-datasets
description: "Use when you need to align cellular datasets while preserving the target biological variation."
---

# Integrate cellular datasets

## Inputs and scope

Recover the biological question, organism/context, existing evidence, code/data, prior decisions and resource budget. Infer routine defaults and record assumptions; ask only for indispensable intent, access or authorization. Read [the biology scientific contract](references/bio-scientific-contract.md), [shared execution contract](references/research-contract.md) and [method decision card](references/method-decision-card.md). Define the explanation or scientific decision this study could change.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Define what populations should align and which condition-specific differences must remain visible.
2. Audit shared cell types, assay compatibility and batch/condition confounding before integration.
3. Fit an integration model on designated development data with preserved raw measurements and covariates.
4. Compare an unintegrated baseline using biological conservation and nuisance-removal diagnostics.
5. Test transfer to held-out donors or batches and report unsupported mappings or overcorrection.

## Checks and failure handling

- Good batch mixing can erase a true condition-specific state; integrated values are not automatically valid inputs for every differential test.
- Verify a tiny supported case before scaling. Declare time, memory, candidate and precision caps; allow at most two diagnosed retries per new configuration within the total budget. Preserve failed, adverse and inconclusive results and record amendments.
- Keep biological and technical replication distinct. Separate source/API correctness, numerical verification, assay validity, association, causal identification and independent mechanistic confirmation.

## Deliverable

An integration comparison and a biological signal-preservation audit. Save actual commands, versions, resources, raw evidence, artifact identities, uncertainty, unresolved alternatives and one next discriminating action.

## Resources

- [Exact task source excerpts](references/source-excerpts.json)
- [Task source reading guide](references/source-notes.md)
- [Biological study record](templates/study-record.json)
- [Mechanism and measurement record](templates/biological-model.json)
