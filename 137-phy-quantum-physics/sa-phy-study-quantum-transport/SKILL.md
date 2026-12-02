---
name: sa-phy-study-quantum-transport
description: "Use when you need to test transport mechanisms in tight-binding systems."
---

# Study quantum transport

## Inputs and scope

Recover the physical question, existing evidence, models, available code/data and resource budget. Infer routine defaults and record assumptions; ask only for indispensable intent, access or authorization. Read [the physics scientific contract](references/phy-scientific-contract.md), [shared execution contract](references/research-contract.md) and [method decision card](references/method-decision-card.md). Define which explanation or scientific decision this work could change.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Define lattice, Hamiltonian, leads, contacts, disorder, bias/energy regime and normalization.
2. Inspect supported scattering assumptions and boundary construction.
3. Check simple channel counts, conservation/unitarity where applicable and analytic transport cases.
4. Converge size, lead/mode selection, energy resolution and independent disorder samples.
5. Use controlled parameter or geometry changes to distinguish contact, interference and bulk mechanisms.

## Checks and failure handling

- A conductance feature can arise from contacts, finite-size or mode thresholds. One disorder realization does not establish a population effect.
- Verify a tiny supported case before scaling. Declare time, memory, candidate and numerical budgets; allow at most two diagnosed retries per new configuration. Retain failed, adverse and inconclusive results and record amendments.
- Separate source/API correctness, numerical verification, physical-model adequacy and independent experimental confirmation. Check units, conventions, relevant limits and the uncertainty attached to the claim.

## Deliverable

A transport model and mechanism-discrimination study with convergence evidence. Save actual commands, versions, resources, raw evidence, artifact identities, unresolved alternatives and one next discriminating action.

## Resources

- [Exact task source excerpts](references/source-excerpts.json)
- [Task source reading guide](references/source-notes.md)
- [Physical study record](templates/study-record.json)
- [Physical model and error budget](templates/physical-model.json)
