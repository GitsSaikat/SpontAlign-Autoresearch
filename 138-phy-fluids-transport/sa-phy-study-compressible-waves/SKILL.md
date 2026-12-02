---
name: sa-phy-study-compressible-waves
description: "Use when you need to investigate compressible flow and wave mechanisms."
---

# Study compressible waves

## Inputs and scope

Recover the physical question, existing evidence, models, available code/data and resource budget. Infer routine defaults and record assumptions; ask only for indispensable intent, access or authorization. Read [the physics scientific contract](references/phy-scientific-contract.md), [shared execution contract](references/research-contract.md) and [method decision card](references/method-decision-card.md). Define which explanation or scientific decision this work could change.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Define thermodynamic closure, acoustic/shock regime, units and initial/boundary states.
2. Choose a supported compressible solver and verify a tractable Riemann or acoustic case.
3. Check shock speed, jump conditions, positivity and total budgets.
4. Stress mesh, CFL, boundary reflections and reconstruction/limiter choices.
5. Use parameter scaling and independent regimes to distinguish physical wave structure from numerical ringing.

## Checks and failure handling

- A shock-capturing scheme may smear or generate features at insufficient resolution. Equation-of-state assumptions affect interpretation.
- Verify a tiny supported case before scaling. Declare time, memory, candidate and numerical budgets; allow at most two diagnosed retries per new configuration. Retain failed, adverse and inconclusive results and record amendments.
- Separate source/API correctness, numerical verification, physical-model adequacy and independent experimental confirmation. Check units, conventions, relevant limits and the uncertainty attached to the claim.

## Deliverable

A compressible-wave dossier with jump and stability evidence. Save actual commands, versions, resources, raw evidence, artifact identities, unresolved alternatives and one next discriminating action.

## Resources

- [Exact task source excerpts](references/source-excerpts.json)
- [Task source reading guide](references/source-notes.md)
- [Physical study record](templates/study-record.json)
- [Physical model and error budget](templates/physical-model.json)
