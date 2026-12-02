---
name: sa-chem-model-chemical-phase-equilibria
description: "Use when you need to study phase behavior with explicit model and stability assumptions."
---

# Model chemical phase equilibria

## Inputs and scope

Recover the chemical question, system/state definitions, physical conditions, existing evidence, code/data and resource budget. Infer routine defaults and record assumptions; ask only for indispensable intent, access or authorization. Read [the chemistry scientific contract](references/chem-scientific-contract.md), [shared execution contract](references/research-contract.md) and [method decision card](references/method-decision-card.md). Define the explanation or scientific decision this work could change.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Define components, phases, conditions, composition and the relevant equilibrium constraints.
2. Choose justified equation-of-state/activity models and versioned interaction parameters.
3. Check component/property coverage, numerical convergence and stability rather than accepting a root alone.
4. Compare limiting cases and independent phase data where available.
5. Report model sensitivity, metastability and conditions where predictions are unsupported.

## Checks and failure handling

- A converged flash result can be the wrong or unstable phase solution; fitted interaction parameters may not transfer to new conditions.
- Verify a tiny supported case before scaling. Declare time, memory, candidate and precision caps; permit at most two diagnosed retries per new configuration within the total budget. Retain failed, adverse and inconclusive outcomes and protocol amendments.
- Separate chemical identity/conventions, source/API correctness, numerical verification, sampling, physical-model adequacy and independent experimental confirmation. Preserve preparation-level replication and the uncertainty attached to the actual claim.

## Deliverable

A phase-equilibrium study with stability and model-domain checks. Save actual commands, versions, resources, raw evidence, artifact identities, uncertainty, unresolved alternatives and one next discriminating action.

## Resources

- [Exact task source excerpts](references/source-excerpts.json)
- [Task source reading guide](references/source-notes.md)
- [Chemical study record](templates/study-record.json)
- [Chemical model and measurement record](templates/chemical-model.json)
