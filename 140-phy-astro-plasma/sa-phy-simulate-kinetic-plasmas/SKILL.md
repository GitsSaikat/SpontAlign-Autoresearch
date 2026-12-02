---
name: sa-phy-simulate-kinetic-plasmas
description: "Use when you need to study particle-in-cell dynamics with controlled numerical artifacts."
---

# Simulate kinetic plasmas

## Inputs and scope

Recover the physical question, existing evidence, models, available code/data and resource budget. Infer routine defaults and record assumptions; ask only for indispensable intent, access or authorization. Read [the physics scientific contract](references/phy-scientific-contract.md), [shared execution contract](references/research-contract.md) and [method decision card](references/method-decision-card.md). Define which explanation or scientific decision this work could change.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Define plasma species/distributions, fields, geometry, boundaries, collisions and target mechanism.
2. Choose documented field/particle algorithms and check a simple orbit or plasma benchmark.
3. Inspect charge conservation, field/particle energy and supported normalization.
4. Refine grid, timestep, particles per cell and domain independently and assess numerical heating/noise.
5. Compare independent initial realizations and theoretical scaling before attributing an instability or transport effect.

## Checks and failure handling

- Numerical heating, finite-particle noise and boundary reflections can seed or imitate plasma effects. More particles alone do not resolve grid/time error.
- Verify a tiny supported case before scaling. Declare time, memory, candidate and numerical budgets; allow at most two diagnosed retries per new configuration. Retain failed, adverse and inconclusive results and record amendments.
- Separate source/API correctness, numerical verification, physical-model adequacy and independent experimental confirmation. Check units, conventions, relevant limits and the uncertainty attached to the claim.

## Deliverable

A PIC model and conservation/noise/refinement study. Save actual commands, versions, resources, raw evidence, artifact identities, unresolved alternatives and one next discriminating action.

## Resources

- [Exact task source excerpts](references/source-excerpts.json)
- [Task source reading guide](references/source-notes.md)
- [Physical study record](templates/study-record.json)
- [Physical model and error budget](templates/physical-model.json)
