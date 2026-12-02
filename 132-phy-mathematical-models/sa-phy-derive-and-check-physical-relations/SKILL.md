---
name: sa-phy-derive-and-check-physical-relations
description: "Use when you need to combine symbolic derivations with independent numerical checks."
---

# Derive and check physical relations

## Inputs and scope

Recover the physical question, existing evidence, models, available code/data and resource budget. Infer routine defaults and record assumptions; ask only for indispensable intent, access or authorization. Read [the physics scientific contract](references/phy-scientific-contract.md), [shared execution contract](references/research-contract.md) and [method decision card](references/method-decision-card.md). Define which explanation or scientific decision this work could change.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. State symbols, domains, regularity, branch choices and approximations before algebra.
2. Derive the relation with traceable intermediate reasoning and use symbolic tools for supported operations.
3. Check substitutions, dimensions, boundary terms and limiting cases independently.
4. Evaluate selected points with controlled precision and compare alternative formulations.
5. Distinguish a derived conditional identity from an unproved conjecture or finite numerical observation.

## Checks and failure handling

- Symbolic simplification depends on assumptions and branch conventions. Numerical agreement at sampled points is not a universal proof.
- Verify a tiny supported case before scaling. Declare time, memory, candidate and numerical budgets; allow at most two diagnosed retries per new configuration. Retain failed, adverse and inconclusive results and record amendments.
- Separate source/API correctness, numerical verification, physical-model adequacy and independent experimental confirmation. Check units, conventions, relevant limits and the uncertainty attached to the claim.

## Deliverable

A reproducible derivation with stated assumptions and independent checks. Save actual commands, versions, resources, raw evidence, artifact identities, unresolved alternatives and one next discriminating action.

## Resources

- [Exact task source excerpts](references/source-excerpts.json)
- [Task source reading guide](references/source-notes.md)
- [Physical study record](templates/study-record.json)
- [Physical model and error budget](templates/physical-model.json)
