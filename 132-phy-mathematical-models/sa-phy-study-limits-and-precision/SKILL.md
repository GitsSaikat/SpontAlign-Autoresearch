---
name: sa-phy-study-limits-and-precision
description: "Use when you need to separate asymptotic physics from floating-point or cancellation artifacts."
---

# Study physical limits and precision

## Inputs and scope

Recover the physical question, existing evidence, models, available code/data and resource budget. Infer routine defaults and record assumptions; ask only for indispensable intent, access or authorization. Read [the physics scientific contract](references/phy-scientific-contract.md), [shared execution contract](references/research-contract.md) and [method decision card](references/method-decision-card.md). Define which explanation or scientific decision this work could change.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Derive tractable zero-coupling, small/large-parameter or continuum limits appropriate to the model.
2. Inspect conditioning, cancellation, overflow and branch sensitivity in the chosen formulation.
3. Compare ordinary and increased precision and independently scaled expressions.
4. Vary approximation parameters separately from arithmetic precision and solver tolerance.
5. Report which discrepancy is asymptotic, numerical or unresolved and choose a discriminating refinement.

## Checks and failure handling

- Increasing precision cannot repair an incorrect model or uncontrolled truncation. Agreement at one precision is not a stability guarantee.
- Verify a tiny supported case before scaling. Declare time, memory, candidate and numerical budgets; allow at most two diagnosed retries per new configuration. Retain failed, adverse and inconclusive results and record amendments.
- Separate source/API correctness, numerical verification, physical-model adequacy and independent experimental confirmation. Check units, conventions, relevant limits and the uncertainty attached to the claim.

## Deliverable

A limit/precision map and numerically stable conditional result. Save actual commands, versions, resources, raw evidence, artifact identities, unresolved alternatives and one next discriminating action.

## Resources

- [Exact task source excerpts](references/source-excerpts.json)
- [Task source reading guide](references/source-notes.md)
- [Physical study record](templates/study-record.json)
- [Physical model and error budget](templates/physical-model.json)
