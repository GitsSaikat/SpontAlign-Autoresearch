---
name: sa-phy-study-gravitational-dynamics
description: "Use when you need to investigate N-body mechanisms with controlled integrators and conservation."
---

# Study gravitational dynamics

## Inputs and scope

Recover the physical question, existing evidence, models, available code/data and resource budget. Infer routine defaults and record assumptions; ask only for indispensable intent, access or authorization. Read [the physics scientific contract](references/phy-scientific-contract.md), [shared execution contract](references/research-contract.md) and [method decision card](references/method-decision-card.md). Define which explanation or scientific decision this work could change.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Define bodies, masses, units, initial conditions, forces, collisions and system boundary.
2. Choose a supported integrator suited to timescale separation, encounters and long-time objectives.
3. Check two-body or other tractable limits and conserved quantities under matching assumptions.
4. Refine timestep/tolerances and compare long-time statistical or orbital observables.
5. Distinguish chaotic trajectory separation, numerical drift and robust dynamical mechanisms.

## Checks and failure handling

- Small energy drift alone does not guarantee correct phase or encounter dynamics. Chaotic path differences need observable-level interpretation.
- Verify a tiny supported case before scaling. Declare time, memory, candidate and numerical budgets; allow at most two diagnosed retries per new configuration. Retain failed, adverse and inconclusive results and record amendments.
- Separate source/API correctness, numerical verification, physical-model adequacy and independent experimental confirmation. Check units, conventions, relevant limits and the uncertainty attached to the claim.

## Deliverable

A gravitational model with reference, refinement and long-time evidence. Save actual commands, versions, resources, raw evidence, artifact identities, unresolved alternatives and one next discriminating action.

## Resources

- [Exact task source excerpts](references/source-excerpts.json)
- [Task source reading guide](references/source-notes.md)
- [Physical study record](templates/study-record.json)
- [Physical model and error budget](templates/physical-model.json)
