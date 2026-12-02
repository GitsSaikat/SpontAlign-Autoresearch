---
name: sa-phy-challenge-flow-closures
description: "Use when you need to evaluate turbulence or transport closures against discriminating evidence."
---

# Challenge flow closures

## Inputs and scope

Recover the physical question, existing evidence, models, available code/data and resource budget. Infer routine defaults and record assumptions; ask only for indispensable intent, access or authorization. Read [the physics scientific contract](references/phy-scientific-contract.md), [shared execution contract](references/research-contract.md) and [method decision card](references/method-decision-card.md). Define which explanation or scientific decision this work could change.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Define unresolved physics, closure assumptions, target regimes and comparison observables.
2. Compare transparent baseline and documented closure choices under matched inputs.
3. Calibrate only on development conditions and record all model tuning.
4. Validate independent regimes, budgets and spatial/temporal statistics with numerical uncertainty controlled.
5. Identify whether agreement reflects correct mechanisms or compensating errors and propose a separating measurement.

## Checks and failure handling

- Agreement with one mean profile does not validate fluctuation, transfer or extrapolation behavior. Do not confuse calibration with confirmation.
- Verify a tiny supported case before scaling. Declare time, memory, candidate and numerical budgets; allow at most two diagnosed retries per new configuration. Retain failed, adverse and inconclusive results and record amendments.
- Separate source/API correctness, numerical verification, physical-model adequacy and independent experimental confirmation. Check units, conventions, relevant limits and the uncertainty attached to the claim.

## Deliverable

A closure comparison with failure regimes and a mechanism-level next test. Save actual commands, versions, resources, raw evidence, artifact identities, unresolved alternatives and one next discriminating action.

## Resources

- [Exact task source excerpts](references/source-excerpts.json)
- [Task source reading guide](references/source-notes.md)
- [Physical study record](templates/study-record.json)
- [Physical model and error budget](templates/physical-model.json)
