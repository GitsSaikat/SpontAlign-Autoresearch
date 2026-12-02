---
name: sa-chem-parameterize-chemical-models
description: "Use when you need to assign molecular interactions without losing chemical identity or validity."
---

# Parameterize chemical models

## Inputs and scope

Recover the chemical question, system/state definitions, physical conditions, existing evidence, code/data and resource budget. Infer routine defaults and record assumptions; ask only for indispensable intent, access or authorization. Read [the chemistry scientific contract](references/chem-scientific-contract.md), [shared execution contract](references/research-contract.md) and [method decision card](references/method-decision-card.md). Define the explanation or scientific decision this work could change.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Define molecular identities, protonation, stereochemistry, target phase and relevant properties.
2. Inspect force-field scope, missing parameters, charge models and mixing/combining rules.
3. Validate topology, atom maps, units and representative energies/forces on tiny fixtures.
4. Compare supported reference properties without fitting and evaluating on the same evidence.
5. Record parameter provenance and uncertain assignments; reject silent fallback parameters.

## Checks and failure handling

- A complete parameter assignment is not proof of transferable physical accuracy.
- Verify a tiny supported case before scaling. Declare time, memory, candidate and precision caps; permit at most two diagnosed retries per new configuration within the total budget. Retain failed, adverse and inconclusive outcomes and protocol amendments.
- Separate chemical identity/conventions, source/API correctness, numerical verification, sampling, physical-model adequacy and independent experimental confirmation. Preserve preparation-level replication and the uncertainty attached to the actual claim.

## Deliverable

A parameter/topology ledger and independent property-check plan. Save actual commands, versions, resources, raw evidence, artifact identities, uncertainty, unresolved alternatives and one next discriminating action.

## Resources

- [Exact task source excerpts](references/source-excerpts.json)
- [Task source reading guide](references/source-notes.md)
- [Chemical study record](templates/study-record.json)
- [Chemical model and measurement record](templates/chemical-model.json)
