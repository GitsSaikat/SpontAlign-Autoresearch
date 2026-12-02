---
name: sa-phy-simulate-particle-transport
description: "Use when you need to study particle passage through matter with controlled physical settings."
---

# Simulate particle transport

## Inputs and scope

Recover the physical question, existing evidence, models, available code/data and resource budget. Infer routine defaults and record assumptions; ask only for indispensable intent, access or authorization. Read [the physics scientific contract](references/phy-scientific-contract.md), [shared execution contract](references/research-contract.md) and [method decision card](references/method-decision-card.md). Define which explanation or scientific decision this work could change.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Define particle/source spectrum, geometry, materials, physical processes and scoring target.
2. Choose a documented physics list and production/transport settings valid for the regime.
3. Check simple geometry, conservation and reference interactions before a full setup.
4. Vary cuts, step settings, geometry and independent histories and retain rare-event uncertainty.
5. Compare appropriate measured/benchmark evidence and separate conditional simulation from operational certification.

## Checks and failure handling

- A production cut and a physical detector threshold are different settings. More simulated histories do not repair a wrong physics model.
- Verify a tiny supported case before scaling. Declare time, memory, candidate and numerical budgets; allow at most two diagnosed retries per new configuration. Retain failed, adverse and inconclusive results and record amendments.
- Separate source/API correctness, numerical verification, physical-model adequacy and independent experimental confirmation. Check units, conventions, relevant limits and the uncertainty attached to the claim.

## Deliverable

A particle-transport model and process/geometry validation record. Save actual commands, versions, resources, raw evidence, artifact identities, unresolved alternatives and one next discriminating action.

## Resources

- [Exact task source excerpts](references/source-excerpts.json)
- [Task source reading guide](references/source-notes.md)
- [Physical study record](templates/study-record.json)
- [Physical model and error budget](templates/physical-model.json)
