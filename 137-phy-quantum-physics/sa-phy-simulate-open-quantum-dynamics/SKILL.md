---
name: sa-phy-simulate-open-quantum-dynamics
description: "Use when you need to study dissipation and coherence under explicit open-system assumptions."
---

# Simulate open quantum dynamics

## Inputs and scope

Recover the physical question, existing evidence, models, available code/data and resource budget. Infer routine defaults and record assumptions; ask only for indispensable intent, access or authorization. Read [the physics scientific contract](references/phy-scientific-contract.md), [shared execution contract](references/research-contract.md) and [method decision card](references/method-decision-card.md). Define which explanation or scientific decision this work could change.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Define Hamiltonian, coupling/bath assumptions, initial state, observables and rate units.
2. Choose a documented master-equation or trajectory method valid for the assumed regime.
3. Check analytic damping/dephasing limits, trace, Hermiticity and positivity as applicable.
4. Refine Hilbert truncation, timestep/tolerances and trajectory sampling separately.
5. Challenge the mechanism through alternative bath/model assumptions and independently selected initial states or observables.

## Checks and failure handling

- Numerical positivity alone does not validate Markov, weak-coupling or secular approximations. Rate conventions can differ by factors of two or 2*pi.
- Verify a tiny supported case before scaling. Declare time, memory, candidate and numerical budgets; allow at most two diagnosed retries per new configuration. Retain failed, adverse and inconclusive results and record amendments.
- Separate source/API correctness, numerical verification, physical-model adequacy and independent experimental confirmation. Check units, conventions, relevant limits and the uncertainty attached to the claim.

## Deliverable

An open-system model and validated conditional dynamics study. Save actual commands, versions, resources, raw evidence, artifact identities, unresolved alternatives and one next discriminating action.

## Resources

- [Exact task source excerpts](references/source-excerpts.json)
- [Task source reading guide](references/source-notes.md)
- [Physical study record](templates/study-record.json)
- [Physical model and error budget](templates/physical-model.json)
