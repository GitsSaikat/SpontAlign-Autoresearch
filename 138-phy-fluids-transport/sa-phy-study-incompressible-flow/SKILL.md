---
name: sa-phy-study-incompressible-flow
description: "Use when you need to investigate viscous flow under controlled pressure and boundary treatment."
---

# Study incompressible flow

## Inputs and scope

Recover the physical question, existing evidence, models, available code/data and resource budget. Infer routine defaults and record assumptions; ask only for indispensable intent, access or authorization. Read [the physics scientific contract](references/phy-scientific-contract.md), [shared execution contract](references/research-contract.md) and [method decision card](references/method-decision-card.md). Define which explanation or scientific decision this work could change.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Define domain, fluid properties, forcing, Reynolds regime and wall/inlet/outlet conditions.
2. Choose documented pressure/velocity formulation and resolve null-space or gauge constraints.
3. Check a Stokes/channel or other tractable case and divergence/flux consistency.
4. Refine mesh, timestep and solver/coupling tolerances separately.
5. Challenge drag, recirculation or instability findings against boundary placement and numerical treatment.

## Checks and failure handling

- Low momentum residuals do not verify incompressibility or boundary fluxes. Gauge choices must not alter physical observables.
- Verify a tiny supported case before scaling. Declare time, memory, candidate and numerical budgets; allow at most two diagnosed retries per new configuration. Retain failed, adverse and inconclusive results and record amendments.
- Separate source/API correctness, numerical verification, physical-model adequacy and independent experimental confirmation. Check units, conventions, relevant limits and the uncertainty attached to the claim.

## Deliverable

An incompressible-flow study with mass/pressure and reference checks. Save actual commands, versions, resources, raw evidence, artifact identities, unresolved alternatives and one next discriminating action.

## Resources

- [Exact task source excerpts](references/source-excerpts.json)
- [Task source reading guide](references/source-notes.md)
- [Physical study record](templates/study-record.json)
- [Physical model and error budget](templates/physical-model.json)
