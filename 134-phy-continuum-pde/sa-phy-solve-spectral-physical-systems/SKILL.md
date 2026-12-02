---
name: sa-phy-solve-spectral-physical-systems
description: "Use when you need to study PDE dynamics with controlled spectral truncation."
---

# Solve spectral physical systems

## Inputs and scope

Recover the physical question, existing evidence, models, available code/data and resource budget. Infer routine defaults and record assumptions; ask only for indispensable intent, access or authorization. Read [the physics scientific contract](references/phy-scientific-contract.md), [shared execution contract](references/research-contract.md) and [method decision card](references/method-decision-card.md). Define which explanation or scientific decision this work could change.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Define domain, basis, boundary/gauge constraints and initial-value, boundary-value or eigenproblem type.
2. Check equation entry and coefficient handling against an analytic/simple system.
3. Choose documented dealiasing, timestepper and constraints and inspect coefficient decay.
4. Refine spectral order, timestep and domain while tracking conserved or dissipated quantities.
5. Check nonlinear transfer and unresolved high-frequency behavior before interpreting a new instability or scaling.

## Checks and failure handling

- Small timestepping error cannot repair aliasing or insufficient spectral resolution. Boundary/gauge conditions must close the problem.
- Verify a tiny supported case before scaling. Declare time, memory, candidate and numerical budgets; allow at most two diagnosed retries per new configuration. Retain failed, adverse and inconclusive results and record amendments.
- Separate source/API correctness, numerical verification, physical-model adequacy and independent experimental confirmation. Check units, conventions, relevant limits and the uncertainty attached to the claim.

## Deliverable

A spectral model and truncation/stability audit. Save actual commands, versions, resources, raw evidence, artifact identities, unresolved alternatives and one next discriminating action.

## Resources

- [Exact task source excerpts](references/source-excerpts.json)
- [Task source reading guide](references/source-notes.md)
- [Physical study record](templates/study-record.json)
- [Physical model and error budget](templates/physical-model.json)
