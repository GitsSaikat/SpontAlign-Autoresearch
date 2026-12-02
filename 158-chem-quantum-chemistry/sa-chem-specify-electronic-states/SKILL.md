---
name: sa-chem-specify-electronic-states
description: "Use when you need to define physically consistent charge, spin and electronic-state calculations."
---

# Specify electronic states

## Inputs and scope

Recover the chemical question, system/state definitions, physical conditions, existing evidence, code/data and resource budget. Infer routine defaults and record assumptions; ask only for indispensable intent, access or authorization. Read [the chemistry scientific contract](references/chem-scientific-contract.md), [shared execution contract](references/research-contract.md) and [method decision card](references/method-decision-card.md). Define the explanation or scientific decision this work could change.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Define geometry, composition, total charge, electron count and target spin/electronic state.
2. Check spin conventions, open-shell treatment, symmetry and candidate competing states.
3. Choose documented state initialization and inspect occupations, spin diagnostics and state continuity.
4. Compare relevant alternatives without equating lowest converged SCF output with the true ground state.
5. Record state identity, unresolved multireference character and the evidence needed for interpretation.

## Checks and failure handling

- A converged SCF solution can be metastable, symmetry-broken or the wrong electronic state.
- Verify a tiny supported case before scaling. Declare time, memory, candidate and precision caps; permit at most two diagnosed retries per new configuration within the total budget. Retain failed, adverse and inconclusive outcomes and protocol amendments.
- Separate chemical identity/conventions, source/API correctness, numerical verification, sampling, physical-model adequacy and independent experimental confirmation. Preserve preparation-level replication and the uncertainty attached to the actual claim.

## Deliverable

An electronic-state contract and competing-state audit. Save actual commands, versions, resources, raw evidence, artifact identities, uncertainty, unresolved alternatives and one next discriminating action.

## Resources

- [Exact task source excerpts](references/source-excerpts.json)
- [Task source reading guide](references/source-notes.md)
- [Chemical study record](templates/study-record.json)
- [Chemical model and measurement record](templates/chemical-model.json)
