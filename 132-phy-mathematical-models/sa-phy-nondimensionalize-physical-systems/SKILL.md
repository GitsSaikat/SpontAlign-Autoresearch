---
name: sa-phy-nondimensionalize-physical-systems
description: "Use when you need to identify controlling scales and dimensionless physical regimes."
---

# Nondimensionalize physical systems

## Inputs and scope

Recover the physical question, existing evidence, models, available code/data and resource budget. Infer routine defaults and record assumptions; ask only for indispensable intent, access or authorization. Read [the physics scientific contract](references/phy-scientific-contract.md), [shared execution contract](references/research-contract.md) and [method decision card](references/method-decision-card.md). Define which explanation or scientific decision this work could change.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Select physically justified reference scales for length, time, mass, fields and relevant energies.
2. Derive dimensionless equations and parameters rather than stripping units without a map.
3. Identify asymptotic regimes, dominant balances and competing scale orderings.
4. Check reconstruction of dimensional predictions and compare systems at matched dimensionless conditions.
5. Propose a scaling collapse or regime-separating experiment and preserve deviations as evidence.

## Checks and failure handling

- A visual data collapse is not proof of universality; fitted scales and selected ranges require independent checks.
- Verify a tiny supported case before scaling. Declare time, memory, candidate and numerical budgets; allow at most two diagnosed retries per new configuration. Retain failed, adverse and inconclusive results and record amendments.
- Separate source/API correctness, numerical verification, physical-model adequacy and independent experimental confirmation. Check units, conventions, relevant limits and the uncertainty attached to the claim.

## Deliverable

A dimensionless model, regime map and testable scaling prediction. Save actual commands, versions, resources, raw evidence, artifact identities, unresolved alternatives and one next discriminating action.

## Resources

- [Exact task source excerpts](references/source-excerpts.json)
- [Task source reading guide](references/source-notes.md)
- [Physical study record](templates/study-record.json)
- [Physical model and error budget](templates/physical-model.json)
