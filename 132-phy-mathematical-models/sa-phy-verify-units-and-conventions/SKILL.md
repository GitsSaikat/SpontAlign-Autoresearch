---
name: sa-phy-verify-units-and-conventions
description: "Use when you need to prevent dimensional, sign and normalization errors in physics."
---

# Verify physical units and conventions

## Inputs and scope

Recover the physical question, existing evidence, models, available code/data and resource budget. Infer routine defaults and record assumptions; ask only for indispensable intent, access or authorization. Read [the physics scientific contract](references/phy-scientific-contract.md), [shared execution contract](references/research-contract.md) and [method decision card](references/method-decision-card.md). Define which explanation or scientific decision this work could change.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Declare unit system, constants, coordinate frames, signs and normalization for every input/output.
2. Distinguish angular/cyclic frequency, amplitude/power, density/integrated quantity and absolute/offset temperatures.
3. Check equations dimensionally and verify representative conversions independently.
4. Test unit changes, coordinate relabelings and expected scaling on tiny examples.
5. Preserve raw measurements and conversion lineage and reject ambiguous conventions before combining results.

## Checks and failure handling

- Radians, Fourier factors and normalization can remain ambiguous even when a unit library accepts an expression.
- Verify a tiny supported case before scaling. Declare time, memory, candidate and numerical budgets; allow at most two diagnosed retries per new configuration. Retain failed, adverse and inconclusive results and record amendments.
- Separate source/API correctness, numerical verification, physical-model adequacy and independent experimental confirmation. Check units, conventions, relevant limits and the uncertainty attached to the claim.

## Deliverable

A convention ledger and independently checked conversion/scaling cases. Save actual commands, versions, resources, raw evidence, artifact identities, unresolved alternatives and one next discriminating action.

## Resources

- [Exact task source excerpts](references/source-excerpts.json)
- [Task source reading guide](references/source-notes.md)
- [Physical study record](templates/study-record.json)
- [Physical model and error budget](templates/physical-model.json)
