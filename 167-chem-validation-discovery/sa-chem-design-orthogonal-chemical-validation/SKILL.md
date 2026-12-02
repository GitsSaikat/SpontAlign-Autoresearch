---
name: sa-chem-design-orthogonal-chemical-validation
description: "Use when you need to choose independent evidence for chemical identity, properties or mechanisms."
---

# Design orthogonal chemical validation

## Inputs and scope

Recover the chemical question, system/state definitions, physical conditions, existing evidence, code/data and resource budget. Infer routine defaults and record assumptions; ask only for indispensable intent, access or authorization. Read [the chemistry scientific contract](references/chem-scientific-contract.md), [shared execution contract](references/research-contract.md) and [method decision card](references/method-decision-card.md). Define the explanation or scientific decision this work could change.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. State the exact identity, property, causal or mechanistic claim requiring validation.
2. Map shared failure modes across current samples, instruments, software and model assumptions.
3. Choose an independent measurement or untargeted prediction with a practical threshold and refuting outcome.
4. Assess whether preparation replication and nuisance precision can discriminate the leading rival.
5. Freeze a bounded prospective protocol and record residual shared assumptions and missing prerequisites.

## Checks and failure handling

- A different software wrapper or assay sharing the same calibration artifact is not fully independent validation.
- Verify a tiny supported case before scaling. Declare time, memory, candidate and precision caps; permit at most two diagnosed retries per new configuration within the total budget. Retain failed, adverse and inconclusive outcomes and protocol amendments.
- Separate chemical identity/conventions, source/API correctness, numerical verification, sampling, physical-model adequacy and independent experimental confirmation. Preserve preparation-level replication and the uncertainty attached to the actual claim.

## Deliverable

An orthogonal evidence plan and explicit confirmation criteria. Save actual commands, versions, resources, raw evidence, artifact identities, uncertainty, unresolved alternatives and one next discriminating action.

## Resources

- [Exact task source excerpts](references/source-excerpts.json)
- [Task source reading guide](references/source-notes.md)
- [Chemical study record](templates/study-record.json)
- [Chemical model and measurement record](templates/chemical-model.json)
