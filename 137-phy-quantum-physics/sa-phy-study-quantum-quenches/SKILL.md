---
name: sa-phy-study-quantum-quenches
description: "Use when you need to investigate nonequilibrium quantum dynamics with controlled time and state truncation."
---

# Study quantum quenches and driving

## Inputs and scope

Recover the physical question, existing evidence, models, available code/data and resource budget. Infer routine defaults and record assumptions; ask only for indispensable intent, access or authorization. Read [the physics scientific contract](references/phy-scientific-contract.md), [shared execution contract](references/research-contract.md) and [method decision card](references/method-decision-card.md). Define which explanation or scientific decision this work could change.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Define initial preparation, drive/quench protocol, Hamiltonian and relevant time scales.
2. Check supported evolution and compare short-time or small-system analytic limits.
3. Refine temporal integration, state/bond truncation and system size independently.
4. Track energy/work, norm or dissipative budgets and entanglement growth as appropriate.
5. Challenge apparent thermalization, localization or periodic response using alternative initial states and untouched observables.

## Checks and failure handling

- Finite-time plateaus and truncation-induced saturation do not establish asymptotic phases or thermalization.
- Verify a tiny supported case before scaling. Declare time, memory, candidate and numerical budgets; allow at most two diagnosed retries per new configuration. Retain failed, adverse and inconclusive results and record amendments.
- Separate source/API correctness, numerical verification, physical-model adequacy and independent experimental confirmation. Check units, conventions, relevant limits and the uncertainty attached to the claim.

## Deliverable

A nonequilibrium study with time/state error budget and rival mechanism tests. Save actual commands, versions, resources, raw evidence, artifact identities, unresolved alternatives and one next discriminating action.

## Resources

- [Exact task source excerpts](references/source-excerpts.json)
- [Task source reading guide](references/source-notes.md)
- [Physical study record](templates/study-record.json)
- [Physical model and error budget](templates/physical-model.json)
