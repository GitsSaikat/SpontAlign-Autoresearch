---
name: sa-phy-evaluate-plasma-regimes
description: "Use when you need to use plasma formulas under explicit physical validity conditions."
---

# Evaluate plasma regimes

## Inputs and scope

Recover the physical question, existing evidence, models, available code/data and resource budget. Infer routine defaults and record assumptions; ask only for indispensable intent, access or authorization. Read [the physics scientific contract](references/phy-scientific-contract.md), [shared execution contract](references/research-contract.md) and [method decision card](references/method-decision-card.md). Define which explanation or scientific decision this work could change.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Define species, charge states, distribution assumptions, density, temperature, fields and units.
2. Select documented plasma quantities and list their validity/ordering assumptions.
3. Check dimensional conversions and tractable parameter limits independently.
4. Compare characteristic scales and times to assess which fluid/kinetic/collisional approximations apply.
5. Propagate measured-input uncertainty and identify an observable that can challenge the selected regime.

## Checks and failure handling

- A formula returning a number does not establish its regime assumptions. Temperature-energy and angular-frequency conventions require explicit checks.
- Verify a tiny supported case before scaling. Declare time, memory, candidate and numerical budgets; allow at most two diagnosed retries per new configuration. Retain failed, adverse and inconclusive results and record amendments.
- Separate source/API correctness, numerical verification, physical-model adequacy and independent experimental confirmation. Check units, conventions, relevant limits and the uncertainty attached to the claim.

## Deliverable

A plasma regime map with input uncertainty and model-validity evidence. Save actual commands, versions, resources, raw evidence, artifact identities, unresolved alternatives and one next discriminating action.

## Resources

- [Exact task source excerpts](references/source-excerpts.json)
- [Task source reading guide](references/source-notes.md)
- [Physical study record](templates/study-record.json)
- [Physical model and error budget](templates/physical-model.json)
