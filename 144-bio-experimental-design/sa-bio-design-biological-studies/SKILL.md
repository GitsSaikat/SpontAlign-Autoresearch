---
name: sa-bio-design-biological-studies
description: "Use when you need to freeze an informative biological experiment or computational study."
---

# Design bounded biological studies

## Inputs and scope

Recover the biological question, organism/context, existing evidence, code/data, prior decisions and resource budget. Infer routine defaults and record assumptions; ask only for indispensable intent, access or authorization. Read [the biology scientific contract](references/bio-scientific-contract.md), [shared execution contract](references/research-contract.md) and [method decision card](references/method-decision-card.md). Define the explanation or scientific decision this study could change.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Define hypothesis, population, biological unit, estimand, primary outcome and practical effect scale.
2. Choose controls, allocation, pairing, blocking, measurement times and independent replication before confirmation.
3. Assess precision or power with a design-matched pilot or simulation, including biological heterogeneity and dropout.
4. Freeze exclusions, candidate family, multiplicity, stopping, protected data and feasible resource caps.
5. Run one tiny end-to-end check, document amendments and proceed with the bounded authorized analysis or experiment plan.

## Checks and failure handling

- Many reads, cells, images or wells from one biological preparation do not create many independent biological replicates.
- Verify a tiny supported case before scaling. Declare time, memory, candidate and precision caps; allow at most two diagnosed retries per new configuration within the total budget. Preserve failed, adverse and inconclusive results and record amendments.
- Keep biological and technical replication distinct. Separate source/API correctness, numerical verification, assay validity, association, causal identification and independent mechanistic confirmation.

## Deliverable

A prespecified local protocol, feasibility record and finite execution plan. Save actual commands, versions, resources, raw evidence, artifact identities, uncertainty, unresolved alternatives and one next discriminating action.

## Resources

- [Exact task source excerpts](references/source-excerpts.json)
- [Task source reading guide](references/source-notes.md)
- [Biological study record](templates/study-record.json)
- [Mechanism and measurement record](templates/biological-model.json)
