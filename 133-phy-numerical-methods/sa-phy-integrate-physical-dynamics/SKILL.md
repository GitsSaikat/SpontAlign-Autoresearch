---
name: sa-phy-integrate-physical-dynamics
description: "Use when you need to choose and validate time integration for physical systems."
---

# Integrate physical dynamics

## Inputs and scope

Recover the physical question, existing evidence, models, available code/data and resource budget. Infer routine defaults and record assumptions; ask only for indispensable intent, access or authorization. Read [the physics scientific contract](references/phy-scientific-contract.md), [shared execution contract](references/research-contract.md) and [method decision card](references/method-decision-card.md). Define which explanation or scientific decision this work could change.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Define state equations, initial conditions, constraints, forcing and relevant timescales.
2. Choose a documented integrator suited to stiffness, Hamiltonian structure, events or dissipation.
3. Test analytic/simple limits, event timing and short-time trajectories independently.
4. Refine timestep/tolerances and inspect stability, drift and long-time observables.
5. Separate temporal error, state truncation and stochastic sampling before interpreting dynamics.

## Checks and failure handling

- Local error control does not automatically bound long-time conserved quantities or chaotic trajectory disagreement.
- Verify a tiny supported case before scaling. Declare time, memory, candidate and numerical budgets; allow at most two diagnosed retries per new configuration. Retain failed, adverse and inconclusive results and record amendments.
- Separate source/API correctness, numerical verification, physical-model adequacy and independent experimental confirmation. Check units, conventions, relevant limits and the uncertainty attached to the claim.

## Deliverable

A time-integration study with observable-level accuracy evidence. Save actual commands, versions, resources, raw evidence, artifact identities, unresolved alternatives and one next discriminating action.

## Resources

- [Exact task source excerpts](references/source-excerpts.json)
- [Task source reading guide](references/source-notes.md)
- [Physical study record](templates/study-record.json)
- [Physical model and error budget](templates/physical-model.json)
