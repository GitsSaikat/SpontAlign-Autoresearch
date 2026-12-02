---
name: sa-chem-challenge-kinetic-explanations
description: "Use when you need to test favored reaction mechanisms against consequential model alternatives."
---

# Challenge kinetic explanations

## Inputs and scope

Recover the chemical question, system/state definitions, physical conditions, existing evidence, code/data and resource budget. Infer routine defaults and record assumptions; ask only for indispensable intent, access or authorization. Read [the chemistry scientific contract](references/chem-scientific-contract.md), [shared execution contract](references/research-contract.md) and [method decision card](references/method-decision-card.md). Define the explanation or scientific decision this work could change.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Recover the selected mechanism, fitted conditions, candidate search and independent validation data.
2. Choose the strongest rival involving missing pathways, transport, speciation or measurement artifacts.
3. Compare prespecified untargeted transient, condition or selectivity predictions within a finite budget.
4. Assess whether the data distinguish models after parameter and model discrepancy uncertainty.
5. Retain failed predictions and revise the mechanism or declare an unresolved equivalence class.

## Checks and failure handling

- Sensitivity ranking identifies influential model parameters under assumptions, not experimentally proven rate-determining chemistry.
- Verify a tiny supported case before scaling. Declare time, memory, candidate and precision caps; permit at most two diagnosed retries per new configuration within the total budget. Retain failed, adverse and inconclusive outcomes and protocol amendments.
- Separate chemical identity/conventions, source/API correctness, numerical verification, sampling, physical-model adequacy and independent experimental confirmation. Preserve preparation-level replication and the uncertainty attached to the actual claim.

## Deliverable

An adversarial kinetic-model audit and a discriminating next study. Save actual commands, versions, resources, raw evidence, artifact identities, uncertainty, unresolved alternatives and one next discriminating action.

## Resources

- [Exact task source excerpts](references/source-excerpts.json)
- [Task source reading guide](references/source-notes.md)
- [Chemical study record](templates/study-record.json)
- [Chemical model and measurement record](templates/chemical-model.json)
