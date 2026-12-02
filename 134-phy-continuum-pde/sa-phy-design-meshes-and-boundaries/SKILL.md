---
name: sa-phy-design-meshes-and-boundaries
description: "Use when you need to preserve geometry and boundary meaning in discretized physics."
---

# Design physical meshes and boundaries

## Inputs and scope

Recover the physical question, existing evidence, models, available code/data and resource budget. Infer routine defaults and record assumptions; ask only for indispensable intent, access or authorization. Read [the physics scientific contract](references/phy-scientific-contract.md), [shared execution contract](references/research-contract.md) and [method decision card](references/method-decision-card.md). Define which explanation or scientific decision this work could change.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Define physical geometry, material interfaces, scales and boundary labels.
2. Generate supported meshes with explicit physical groups, element order and resolution criteria.
3. Inspect topology, element quality, curved geometry and tag preservation through export/import.
4. Test boundary application on a tiny case and refine geometry separately from solution approximation.
5. Report observable sensitivity to mesh anisotropy, interfaces and boundary placement.

## Checks and failure handling

- A visually smooth mesh does not establish correct material/interface tags or resolved physical scales.
- Verify a tiny supported case before scaling. Declare time, memory, candidate and numerical budgets; allow at most two diagnosed retries per new configuration. Retain failed, adverse and inconclusive results and record amendments.
- Separate source/API correctness, numerical verification, physical-model adequacy and independent experimental confirmation. Check units, conventions, relevant limits and the uncertainty attached to the claim.

## Deliverable

A geometry/mesh contract with round-trip and boundary checks. Save actual commands, versions, resources, raw evidence, artifact identities, unresolved alternatives and one next discriminating action.

## Resources

- [Exact task source excerpts](references/source-excerpts.json)
- [Task source reading guide](references/source-notes.md)
- [Physical study record](templates/study-record.json)
- [Physical model and error budget](templates/physical-model.json)
