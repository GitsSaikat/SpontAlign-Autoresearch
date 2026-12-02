---
name: sa-chem-map-chemical-representations
description: "Use when you need to test atom, topology and feature correspondence across chemical tools."
---

# Map chemical representations

## Inputs and scope

Recover the chemical question, system/state definitions, physical conditions, existing evidence, code/data and resource budget. Infer routine defaults and record assumptions; ask only for indispensable intent, access or authorization. Read [the chemistry scientific contract](references/chem-scientific-contract.md), [shared execution contract](references/research-contract.md) and [method decision card](references/method-decision-card.md). Define the explanation or scientific decision this work could change.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Define what identity and observable must remain invariant across formats or tool interfaces.
2. Trace atom ordering, bond perception, protonation, stereochemistry, units and topology metadata.
3. Validate representative round trips and atom/feature maps using explicit tiny reference structures.
4. Inspect lossy fields and distinguish expected representation changes from chemical identity changes.
5. Preserve mappings, failed cases and version-specific assumptions in every downstream handoff.

## Checks and failure handling

- Two wrappers can share the same perception engine; their agreement is not independent validation of chemical identity.
- Verify a tiny supported case before scaling. Declare time, memory, candidate and precision caps; permit at most two diagnosed retries per new configuration within the total budget. Retain failed, adverse and inconclusive outcomes and protocol amendments.
- Separate chemical identity/conventions, source/API correctness, numerical verification, sampling, physical-model adequacy and independent experimental confirmation. Preserve preparation-level replication and the uncertainty attached to the actual claim.

## Deliverable

A representation interoperability record and tested identity invariants. Save actual commands, versions, resources, raw evidence, artifact identities, uncertainty, unresolved alternatives and one next discriminating action.

## Resources

- [Exact task source excerpts](references/source-excerpts.json)
- [Task source reading guide](references/source-notes.md)
- [Chemical study record](templates/study-record.json)
- [Chemical model and measurement record](templates/chemical-model.json)
