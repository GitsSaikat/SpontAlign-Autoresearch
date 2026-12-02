---
name: sa-phy-design-next-physical-experiments
description: "Use when you need to choose measurements that reduce consequential physical uncertainty."
---

# Design the next physical experiment

## Inputs and scope

Recover the physical question, existing evidence, models, available code/data and resource budget. Infer routine defaults and record assumptions; ask only for indispensable intent, access or authorization. Read [the physics scientific contract](references/phy-scientific-contract.md), [shared execution contract](references/research-contract.md) and [method decision card](references/method-decision-card.md). Define which explanation or scientific decision this work could change.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Recover rival models, parameter uncertainty, prior failed studies and feasible apparatus/resource constraints.
2. List candidate measurements/interventions and derive predicted results under each mechanism.
3. Compare expected discrimination or information under explicit assumptions, noise and cost.
4. Select the smallest informative design and freeze analysis, controls, stopping and harm/operating constraints as relevant.
5. Update beliefs from actual evidence and save the next decision without claiming unperformed measurements.

## Checks and failure handling

- Expected information depends on assumed models and priors. A selected plan is not executed experimental evidence or hardware authorization.
- Verify a tiny supported case before scaling. Declare time, memory, candidate and numerical budgets; allow at most two diagnosed retries per new configuration. Retain failed, adverse and inconclusive results and record amendments.
- Separate source/API correctness, numerical verification, physical-model adequacy and independent experimental confirmation. Check units, conventions, relevant limits and the uncertainty attached to the claim.

## Deliverable

A ranked measurement plan and one bounded next experiment. Save actual commands, versions, resources, raw evidence, artifact identities, unresolved alternatives and one next discriminating action.

## Resources

- [Exact task source excerpts](references/source-excerpts.json)
- [Task source reading guide](references/source-notes.md)
- [Physical study record](templates/study-record.json)
- [Physical model and error budget](templates/physical-model.json)
