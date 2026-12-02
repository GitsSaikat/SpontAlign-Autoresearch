---
name: sa-phy-audit-physics-source-support
description: "Use when you need to choose documented physical operations without overstating the compact source archive."
---

# Audit physics source support

## Inputs and scope

Recover the physical question, existing evidence, models, available code/data and resource budget. Infer routine defaults and record assumptions; ask only for indispensable intent, access or authorization. Read [the physics scientific contract](references/phy-scientific-contract.md), [shared execution contract](references/research-contract.md) and [method decision card](references/method-decision-card.md). Define which explanation or scientific decision this work could change.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Inspect original provenance, component pins, omitted-source records, exact excerpts and available native files.
2. Match substantive method definitions, API source and worked examples to the exact proposed operation; use reference outputs for comparisons.
3. Check whether all required model assumptions, signatures, inputs and dependent components are actually present.
4. Choose the smallest operation whose inputs, equations or signature, conventions and outputs are explicitly defined in the retained source.
5. Record source-inspected, syntax-checked, API-executed and physical evidence as separate states.

## Checks and failure handling

- The compact MPB capture contains only COPYING/README and pymatgen is mostly metadata plus a CLI source. Neither supplies a full numerical-method manual.
- Verify a tiny supported case before scaling. Declare time, memory, candidate and numerical budgets; allow at most two diagnosed retries per new configuration. Retain failed, adverse and inconclusive results and record amendments.
- Separate source/API correctness, numerical verification, physical-model adequacy and independent experimental confirmation. Check units, conventions, relevant limits and the uncertainty attached to the claim.

## Deliverable

A task-specific documented-operation and verification record. Save actual commands, versions, resources, raw evidence, artifact identities, unresolved alternatives and one next discriminating action.

## Resources

- [Exact task source excerpts](references/source-excerpts.json)
- [Task source reading guide](references/source-notes.md)
- [Physical study record](templates/study-record.json)
- [Physical model and error budget](templates/physical-model.json)
