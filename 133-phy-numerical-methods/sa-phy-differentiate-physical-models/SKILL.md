---
name: sa-phy-differentiate-physical-models
description: "Use when you need to verify gradients and sensitivities in physical inference or design."
---

# Differentiate physical models

## Inputs and scope

Recover the physical question, existing evidence, models, available code/data and resource budget. Infer routine defaults and record assumptions; ask only for indispensable intent, access or authorization. Read [the physics scientific contract](references/phy-scientific-contract.md), [shared execution contract](references/research-contract.md) and [method decision card](references/method-decision-card.md). Define which explanation or scientific decision this work could change.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Define the physical objective, input/output units, parameterization and derivative convention.
2. Inspect differentiability through solver convergence, events, constraints and complex-valued operations.
3. Compare supported automatic/symbolic derivatives with finite differences over justified step sizes.
4. Check scaled directional derivatives and sensitivity to numerical tolerances and precision.
5. Use verified sensitivities to design a discriminating measurement or bounded optimization study.

## Checks and failure handling

- An automatic derivative is the derivative of the implemented computation; it need not approximate the intended continuum sensitivity.
- Verify a tiny supported case before scaling. Declare time, memory, candidate and numerical budgets; allow at most two diagnosed retries per new configuration. Retain failed, adverse and inconclusive results and record amendments.
- Separate source/API correctness, numerical verification, physical-model adequacy and independent experimental confirmation. Check units, conventions, relevant limits and the uncertainty attached to the claim.

## Deliverable

A derivative verification record and sensitivity-informed study plan. Save actual commands, versions, resources, raw evidence, artifact identities, unresolved alternatives and one next discriminating action.

## Resources

- [Exact task source excerpts](references/source-excerpts.json)
- [Task source reading guide](references/source-notes.md)
- [Physical study record](templates/study-record.json)
- [Physical model and error budget](templates/physical-model.json)
