---
name: sa-chem-define-crystalline-chemical-models
description: "Use when you need to preserve composition and symmetry meaning in solid-state studies."
---

# Define crystalline chemical models

## Inputs and scope

Recover the chemical question, system/state definitions, physical conditions, existing evidence, code/data and resource budget. Infer routine defaults and record assumptions; ask only for indispensable intent, access or authorization. Read [the chemistry scientific contract](references/chem-scientific-contract.md), [shared execution contract](references/research-contract.md) and [method decision card](references/method-decision-card.md). Define the explanation or scientific decision this work could change.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Define composition, occupancy, charge/magnetism, unit cell and the physical state being modeled.
2. Validate coordinate, periodicity, primitive/conventional-cell and symmetry-tolerance conventions.
3. Check whether disorder, defects or magnetic order are represented or idealized away.
4. Compare equivalent cell descriptions through explicit invariants without forcing unjustified symmetry.
5. Record the exact structure/symmetry operation, tolerance, magnetic-order convention and chemical interpretation.

## Checks and failure handling

- A symmetry assignment depends on tolerances and modeled order; use the exact retained structure-interface or magnetic-dataset definition.
- Verify a tiny supported case before scaling. Declare time, memory, candidate and precision caps; permit at most two diagnosed retries per new configuration within the total budget. Retain failed, adverse and inconclusive outcomes and protocol amendments.
- Separate chemical identity/conventions, source/API correctness, numerical verification, sampling, physical-model adequacy and independent experimental confirmation. Preserve preparation-level replication and the uncertainty attached to the actual claim.

## Deliverable

A crystalline-state contract and symmetry/representation audit. Save actual commands, versions, resources, raw evidence, artifact identities, uncertainty, unresolved alternatives and one next discriminating action.

## Resources

- [Exact task source excerpts](references/source-excerpts.json)
- [Task source reading guide](references/source-notes.md)
- [Chemical study record](templates/study-record.json)
- [Chemical model and measurement record](templates/chemical-model.json)
