---
name: sa-bio-build-biological-mechanisms
description: "Use when you need to translate biological intuition into rival quantitative models."
---

# Build competing biological mechanisms

## Inputs and scope

Recover the biological question, organism/context, existing evidence, code/data, prior decisions and resource budget. Infer routine defaults and record assumptions; ask only for indispensable intent, access or authorization. Read [the biology scientific contract](references/bio-scientific-contract.md), [shared execution contract](references/research-contract.md) and [method decision card](references/method-decision-card.md). Define the explanation or scientific decision this study could change.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Define organisms, cells, molecules or ecological units, their interactions and the observation process.
2. Write the smallest causal graph, reaction model or population model consistent with the proposed explanation.
3. Derive signs, temporal ordering, dose dependence or context dependence that distinguish the mechanism from a rival.
4. Check dimensional consistency, conservation, plausible ranges and identifiable parameter combinations.
5. Choose one accessible perturbation or observation that can separate predictions after nuisance uncertainty.

## Checks and failure handling

- A model can reproduce an endpoint through multiple parameter combinations or mechanisms. Fit alone does not select the biological explanation.
- Verify a tiny supported case before scaling. Declare time, memory, candidate and precision caps; allow at most two diagnosed retries per new configuration within the total budget. Preserve failed, adverse and inconclusive results and record amendments.
- Keep biological and technical replication distinct. Separate source/API correctness, numerical verification, assay validity, association, causal identification and independent mechanistic confirmation.

## Deliverable

A mechanism comparison with equations, assumptions and discriminating predictions. Save actual commands, versions, resources, raw evidence, artifact identities, uncertainty, unresolved alternatives and one next discriminating action.

## Resources

- [Exact task source excerpts](references/source-excerpts.json)
- [Task source reading guide](references/source-notes.md)
- [Biological study record](templates/study-record.json)
- [Mechanism and measurement record](templates/biological-model.json)
