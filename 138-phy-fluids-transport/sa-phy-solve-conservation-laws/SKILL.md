---
name: sa-phy-solve-conservation-laws
description: "Use when you need to study wave and flux dynamics with verified conservation."
---

# Solve physical conservation laws

## Inputs and scope

Recover the physical question, existing evidence, models, available code/data and resource budget. Infer routine defaults and record assumptions; ask only for indispensable intent, access or authorization. Read [the physics scientific contract](references/phy-scientific-contract.md), [shared execution contract](references/research-contract.md) and [method decision card](references/method-decision-card.md). Define which explanation or scientific decision this work could change.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Define conserved variables, fluxes, source terms, equation of state and boundary data.
2. Choose documented Riemann/flux methods and a known shock/contact or smooth-wave test.
3. Check conservation, positivity/entropy behavior where appropriate and boundary flux accounting.
4. Refine grid, timestep/CFL and limiter settings while tracking the physical observable.
5. Separate numerical diffusion/dispersion and source discretization from the proposed wave mechanism.

## Checks and failure handling

- A visually sharp solution can be nonconservative or unstable. Shock position and integral quantities need separate accuracy checks.
- Verify a tiny supported case before scaling. Declare time, memory, candidate and numerical budgets; allow at most two diagnosed retries per new configuration. Retain failed, adverse and inconclusive results and record amendments.
- Separate source/API correctness, numerical verification, physical-model adequacy and independent experimental confirmation. Check units, conventions, relevant limits and the uncertainty attached to the claim.

## Deliverable

A conservation-law calculation with flux and refinement verification. Save actual commands, versions, resources, raw evidence, artifact identities, unresolved alternatives and one next discriminating action.

## Resources

- [Exact task source excerpts](references/source-excerpts.json)
- [Task source reading guide](references/source-notes.md)
- [Physical study record](templates/study-record.json)
- [Physical model and error budget](templates/physical-model.json)
