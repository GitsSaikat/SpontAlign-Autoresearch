---
name: sa-phy-study-diffusion-and-phase-fields
description: "Use when you need to test transport and phase-field mechanisms with conservation and scale checks."
---

# Study diffusion and phase fields

## Inputs and scope

Recover the physical question, existing evidence, models, available code/data and resource budget. Infer routine defaults and record assumptions; ask only for indispensable intent, access or authorization. Read [the physics scientific contract](references/phy-scientific-contract.md), [shared execution contract](references/research-contract.md) and [method decision card](references/method-decision-card.md). Define which explanation or scientific decision this work could change.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Define transported/order variables, free-energy or constitutive model, mobility and boundary/source terms.
2. Derive the relevant conservation or dissipation law and characteristic interface/transport scales.
3. Check a manufactured diffusion or simple phase-field case before coupled dynamics.
4. Refine interface resolution, timestep and nonlinear/coupling tolerances separately.
5. Challenge pattern or coarsening claims using domain size, noise/initial-state and model-parameter alternatives.

## Checks and failure handling

- A numerical pattern can depend on mesh anisotropy or unresolved interfaces. A free-energy decrease alone does not establish the correct kinetics.
- Verify a tiny supported case before scaling. Declare time, memory, candidate and numerical budgets; allow at most two diagnosed retries per new configuration. Retain failed, adverse and inconclusive results and record amendments.
- Separate source/API correctness, numerical verification, physical-model adequacy and independent experimental confirmation. Check units, conventions, relevant limits and the uncertainty attached to the claim.

## Deliverable

A transport/phase-field model with budget and regime verification. Save actual commands, versions, resources, raw evidence, artifact identities, unresolved alternatives and one next discriminating action.

## Resources

- [Exact task source excerpts](references/source-excerpts.json)
- [Task source reading guide](references/source-notes.md)
- [Physical study record](templates/study-record.json)
- [Physical model and error budget](templates/physical-model.json)
