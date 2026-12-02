---
name: sa-phy-confirm-physical-discoveries
description: "Use when you need to test selected physical findings under frozen independent confirmation."
---

# Confirm physical discoveries

## Inputs and scope

Recover the physical question, existing evidence, models, available code/data and resource budget. Infer routine defaults and record assumptions; ask only for indispensable intent, access or authorization. Read [the physics scientific contract](references/phy-scientific-contract.md), [shared execution contract](references/research-contract.md) and [method decision card](references/method-decision-card.md). Define which explanation or scientific decision this work could change.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Freeze mechanism, observables, model, inputs, analysis, refinement gates and practical effect threshold.
2. Select independent preparations, devices, datasets, physical regimes or reference methods appropriate to the claim.
3. Keep all hypothesis/model selection outside confirmation and log access and amendments.
4. Execute the fixed study and report positive, null, adverse and inconclusive outcomes with proper uncertainty.
5. Distinguish numerical reproduction, empirical replication and transfer to new physical regimes.

## Checks and failure handling

- Another seed or solver run on the same selected model/data is not independent empirical confirmation. Novelty requires a primary-literature check.
- Verify a tiny supported case before scaling. Declare time, memory, candidate and numerical budgets; allow at most two diagnosed retries per new configuration. Retain failed, adverse and inconclusive results and record amendments.
- Separate source/API correctness, numerical verification, physical-model adequacy and independent experimental confirmation. Check units, conventions, relevant limits and the uncertainty attached to the claim.

## Deliverable

A prospective confirmation record with frozen identities and honest scientific status. Save actual commands, versions, resources, raw evidence, artifact identities, unresolved alternatives and one next discriminating action.

## Resources

- [Exact task source excerpts](references/source-excerpts.json)
- [Task source reading guide](references/source-notes.md)
- [Physical study record](templates/study-record.json)
- [Physical model and error budget](templates/physical-model.json)
