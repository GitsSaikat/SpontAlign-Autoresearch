---
name: sa-phy-estimate-thermodynamic-observables
description: "Use when you need to infer thermodynamic quantities from correlated physical samples."
---

# Estimate thermodynamic observables

## Inputs and scope

Recover the physical question, existing evidence, models, available code/data and resource budget. Infer routine defaults and record assumptions; ask only for indispensable intent, access or authorization. Read [the physics scientific contract](references/phy-scientific-contract.md), [shared execution contract](references/research-contract.md) and [method decision card](references/method-decision-card.md). Define which explanation or scientific decision this work could change.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Define ensemble, observable, averaging measure, units and equilibration rule.
2. Inspect autocorrelation, stationarity and independent simulation/experimental units.
3. Estimate means, fluctuations or response quantities using justified effective sampling/block methods.
4. Stress finite-size, run length, thermostat and initial-state effects.
5. Compare equilibrium identities or independent reference values and retain metastability or non-equilibration evidence.

## Checks and failure handling

- Many stored frames are not many independent samples. A stationary-looking trace can remain trapped in a metastable state.
- Verify a tiny supported case before scaling. Declare time, memory, candidate and numerical budgets; allow at most two diagnosed retries per new configuration. Retain failed, adverse and inconclusive results and record amendments.
- Separate source/API correctness, numerical verification, physical-model adequacy and independent experimental confirmation. Check units, conventions, relevant limits and the uncertainty attached to the claim.

## Deliverable

An ensemble/observable contract with sampling and finite-size uncertainty. Save actual commands, versions, resources, raw evidence, artifact identities, unresolved alternatives and one next discriminating action.

## Resources

- [Exact task source excerpts](references/source-excerpts.json)
- [Task source reading guide](references/source-notes.md)
- [Physical study record](templates/study-record.json)
- [Physical model and error budget](templates/physical-model.json)
