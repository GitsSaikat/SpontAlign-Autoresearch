---
name: sa-chem-audit-chemistry-source-support
description: "Use when you need to choose documented chemical operations without overstating source coverage."
---

# Audit chemistry source support

## Inputs and scope

Recover the chemical question, system/state definitions, physical conditions, existing evidence, code/data and resource budget. Infer routine defaults and record assumptions; ask only for indispensable intent, access or authorization. Read [the chemistry scientific contract](references/chem-scientific-contract.md), [shared execution contract](references/research-contract.md) and [method decision card](references/method-decision-card.md). Define the explanation or scientific decision this work could change.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Inspect original provenance, component pins, exact sections, native availability and collector issues.
2. Select substantive method definitions, API implementations and worked examples by the operation they explicitly specify.
3. Check task-required equations, assumptions, API/input definitions, fixtures and edition compatibility.
4. Execute only the selected operation with explicit inputs, definitions, conventions and output checks; carry out analytical reasoning from stated equations.
5. Record source inspection, numerical/API execution and experimental validation as separate states.

## Checks and failure handling

- Use the retained pymatgen structure interface, spglib magnetic-dataset definitions and cclib attribute/orbital definitions for those specific operations.
- Verify a tiny supported case before scaling. Declare time, memory, candidate and precision caps; permit at most two diagnosed retries per new configuration within the total budget. Retain failed, adverse and inconclusive outcomes and protocol amendments.
- Separate chemical identity/conventions, source/API correctness, numerical verification, sampling, physical-model adequacy and independent experimental confirmation. Preserve preparation-level replication and the uncertainty attached to the actual claim.

## Deliverable

A task-specific documented-operation and verification record. Save actual commands, versions, resources, raw evidence, artifact identities, uncertainty, unresolved alternatives and one next discriminating action.

## Resources

- [Exact task source excerpts](references/source-excerpts.json)
- [Task source reading guide](references/source-notes.md)
- [Chemical study record](templates/study-record.json)
- [Chemical model and measurement record](templates/chemical-model.json)
