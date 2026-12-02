---
name: sa-bio-design-next-biological-experiments
description: "Use when you need to choose a feasible next study that distinguishes biological explanations."
---

# Design next biological experiments

## Inputs and scope

Recover the biological question, organism/context, existing evidence, code/data, prior decisions and resource budget. Infer routine defaults and record assumptions; ask only for indispensable intent, access or authorization. Read [the biology scientific contract](references/bio-scientific-contract.md), [shared execution contract](references/research-contract.md) and [method decision card](references/method-decision-card.md). Define the explanation or scientific decision this study could change.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Recover unresolved rival predictions, nuisance parameters, failed attempts and the remaining resource budget.
2. Generate candidate controls, time points, independent units or orthogonal measurements that change a scientific decision.
3. Assess identifiability and expected precision under biological and measurement uncertainty.
4. Choose one smallest informative design and prespecify allocation, primary contrast, stopping and refuting outcomes.
5. Deliver a reviewable protocol; execute only already authorized computational work or experiments within established scope.

## Checks and failure handling

- An information-gain calculation depends on its assumed models. Extra measurements on the same unit may not resolve biological nonidentification.
- Verify a tiny supported case before scaling. Declare time, memory, candidate and precision caps; allow at most two diagnosed retries per new configuration within the total budget. Preserve failed, adverse and inconclusive results and record amendments.
- Keep biological and technical replication distinct. Separate source/API correctness, numerical verification, assay validity, association, causal identification and independent mechanistic confirmation.

## Deliverable

A ranked design comparison and one bounded next-study protocol. Save actual commands, versions, resources, raw evidence, artifact identities, uncertainty, unresolved alternatives and one next discriminating action.

## Resources

- [Exact task source excerpts](references/source-excerpts.json)
- [Task source reading guide](references/source-notes.md)
- [Biological study record](templates/study-record.json)
- [Mechanism and measurement record](templates/biological-model.json)
