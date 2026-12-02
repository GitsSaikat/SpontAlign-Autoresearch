---
name: sa-phy-simulate-atomistic-dynamics
description: "Use when you need to study atomic motion under explicit interaction and ensemble assumptions."
---

# Simulate atomistic dynamics

## Inputs and scope

Recover the physical question, existing evidence, models, available code/data and resource budget. Infer routine defaults and record assumptions; ask only for indispensable intent, access or authorization. Read [the physics scientific contract](references/phy-scientific-contract.md), [shared execution contract](references/research-contract.md) and [method decision card](references/method-decision-card.md). Define which explanation or scientific decision this work could change.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Define composition, geometry, interaction potential, boundaries, units and target ensemble.
2. Verify potential identity/domain and initial structure with a tiny known-answer case.
3. Choose supported integration and ensemble control and distinguish equilibration from production.
4. Check energy/temperature/pressure behavior, timestep and finite-size sensitivity.
5. Report physical observables with independent sampling uncertainty and potential/model sensitivity.

## Checks and failure handling

- Stable trajectories do not validate an interaction potential or thermodynamic ensemble. Thermostat artifacts can affect dynamical observables.
- Verify a tiny supported case before scaling. Declare time, memory, candidate and numerical budgets; allow at most two diagnosed retries per new configuration. Retain failed, adverse and inconclusive results and record amendments.
- Separate source/API correctness, numerical verification, physical-model adequacy and independent experimental confirmation. Check units, conventions, relevant limits and the uncertainty attached to the claim.

## Deliverable

An atomistic model, equilibration record and verified production-study plan/results. Save actual commands, versions, resources, raw evidence, artifact identities, unresolved alternatives and one next discriminating action.

## Resources

- [Exact task source excerpts](references/source-excerpts.json)
- [Task source reading guide](references/source-notes.md)
- [Physical study record](templates/study-record.json)
- [Physical model and error budget](templates/physical-model.json)
