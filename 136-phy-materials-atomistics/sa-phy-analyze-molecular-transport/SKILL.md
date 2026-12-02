---
name: sa-phy-analyze-molecular-transport
description: "Use when you need to extract dynamical correlations and transport observables from trajectories."
---

# Analyze molecular transport

## Inputs and scope

Recover the physical question, existing evidence, models, available code/data and resource budget. Infer routine defaults and record assumptions; ask only for indispensable intent, access or authorization. Read [the physics scientific contract](references/phy-scientific-contract.md), [shared execution contract](references/research-contract.md) and [method decision card](references/method-decision-card.md). Define which explanation or scientific decision this work could change.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Define particles/groups, coordinates, periodic boundaries, time units and target transport quantity.
2. Validate wrapping/unwrapping, selections and trajectory transformations on tiny cases.
3. Compute supported displacement or correlation observables with explicit normalization and ensemble assumptions.
4. Assess fitting/integration windows, sampling correlation, finite-size and thermostat effects.
5. Compare independent trajectory replicas or reference relations before interpreting a transport mechanism.

## Checks and failure handling

- A linear mean-square-displacement segment chosen after inspection can bias diffusion estimates. Drift and periodic wrapping can create false transport.
- Verify a tiny supported case before scaling. Declare time, memory, candidate and numerical budgets; allow at most two diagnosed retries per new configuration. Retain failed, adverse and inconclusive results and record amendments.
- Separate source/API correctness, numerical verification, physical-model adequacy and independent experimental confirmation. Check units, conventions, relevant limits and the uncertainty attached to the claim.

## Deliverable

A trajectory/transport record with window and finite-size sensitivity. Save actual commands, versions, resources, raw evidence, artifact identities, unresolved alternatives and one next discriminating action.

## Resources

- [Exact task source excerpts](references/source-excerpts.json)
- [Task source reading guide](references/source-notes.md)
- [Physical study record](templates/study-record.json)
- [Physical model and error budget](templates/physical-model.json)
