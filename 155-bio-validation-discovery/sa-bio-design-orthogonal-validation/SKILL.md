---
name: sa-bio-design-orthogonal-validation
description: "Use when you need to choose independent evidence for a biological mechanism."
---

# Design orthogonal biological validation

## Inputs and scope

Recover the biological question, organism/context, existing evidence, code/data, prior decisions and resource budget. Infer routine defaults and record assumptions; ask only for indispensable intent, access or authorization. Read [the biology scientific contract](references/bio-scientific-contract.md), [shared execution contract](references/research-contract.md) and [method decision card](references/method-decision-card.md). Define the explanation or scientific decision this study could change.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. State the exact association, predicted mechanism or functional claim to validate.
2. Identify shared failure modes in the current assays, processing, samples and models.
3. Choose a distinct measurement or design with a prespecified prediction and practical threshold.
4. Assess whether controls, biological units and nuisance precision can distinguish the rival explanation.
5. Freeze a bounded reviewable protocol and report residual shared assumptions or unavailable prerequisites.

## Checks and failure handling

- Two assays sharing the same selected specimens, reagent artifact or processing bias are not fully independent validation.
- Verify a tiny supported case before scaling. Declare time, memory, candidate and precision caps; allow at most two diagnosed retries per new configuration within the total budget. Preserve failed, adverse and inconclusive results and record amendments.
- Keep biological and technical replication distinct. Separate source/API correctness, numerical verification, assay validity, association, causal identification and independent mechanistic confirmation.

## Deliverable

An orthogonal evidence plan with failure-mode coverage and refuting criteria. Save actual commands, versions, resources, raw evidence, artifact identities, uncertainty, unresolved alternatives and one next discriminating action.

## Resources

- [Exact task source excerpts](references/source-excerpts.json)
- [Task source reading guide](references/source-notes.md)
- [Biological study record](templates/study-record.json)
- [Mechanism and measurement record](templates/biological-model.json)
