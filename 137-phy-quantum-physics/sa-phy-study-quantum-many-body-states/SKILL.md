---
name: sa-phy-study-quantum-many-body-states
description: "Use when you need to compare many-body ground or excited states with controlled approximation."
---

# Study quantum many-body states

## Inputs and scope

Recover the physical question, existing evidence, models, available code/data and resource budget. Infer routine defaults and record assumptions; ask only for indispensable intent, access or authorization. Read [the physics scientific contract](references/phy-scientific-contract.md), [shared execution contract](references/research-contract.md) and [method decision card](references/method-decision-card.md). Define which explanation or scientific decision this work could change.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Define model, boundaries, quantum numbers, state target and observables.
2. Choose exact diagonalization or supported tensor-network methods and inspect component compatibility.
3. Validate small systems against an independently expressed full-space solution.
4. Converge size, bond dimension, truncation, sweeps and starts while tracking energy variance and relevant observables.
5. Distinguish finite-size, metastable optimization and entanglement-truncation effects from physical phases.

## Checks and failure handling

- Low variational energy alone does not certify every correlation or excitation. ITensors and ITensorMPS have separate pinned components/APIs.
- Verify a tiny supported case before scaling. Declare time, memory, candidate and numerical budgets; allow at most two diagnosed retries per new configuration. Retain failed, adverse and inconclusive results and record amendments.
- Separate source/API correctness, numerical verification, physical-model adequacy and independent experimental confirmation. Check units, conventions, relevant limits and the uncertainty attached to the claim.

## Deliverable

A many-body state study with independent small references and approximation checks. Save actual commands, versions, resources, raw evidence, artifact identities, unresolved alternatives and one next discriminating action.

## Resources

- [Exact task source excerpts](references/source-excerpts.json)
- [Task source reading guide](references/source-notes.md)
- [Physical study record](templates/study-record.json)
- [Physical model and error budget](templates/physical-model.json)
