---
name: sa-phy-verify-space-time-coordinates
description: "Use when you need to preserve astronomical coordinate and time semantics."
---

# Verify space and time coordinates

## Inputs and scope

Recover the physical question, existing evidence, models, available code/data and resource budget. Infer routine defaults and record assumptions; ask only for indispensable intent, access or authorization. Read [the physics scientific contract](references/phy-scientific-contract.md), [shared execution contract](references/research-contract.md) and [method decision card](references/method-decision-card.md). Define which explanation or scientific decision this work could change.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Define coordinate frames, origins, projections, time scales, epochs, units and observer metadata.
2. Inspect supported transforms and required ephemerides or calibration inputs.
3. Check round trips and hand-verifiable coordinate/time cases.
4. Propagate coordinate/time/calibration uncertainty and inspect missing metadata.
5. Stress frame/epoch choices before interpreting alignment, motion or timing signals.

## Checks and failure handling

- A valid coordinate transform does not establish correct observer/epoch metadata. UTC, TAI, TT and other time scales are not interchangeable.
- Verify a tiny supported case before scaling. Declare time, memory, candidate and numerical budgets; allow at most two diagnosed retries per new configuration. Retain failed, adverse and inconclusive results and record amendments.
- Separate source/API correctness, numerical verification, physical-model adequacy and independent experimental confirmation. Check units, conventions, relevant limits and the uncertainty attached to the claim.

## Deliverable

A frame/time contract and independently checked transformation record. Save actual commands, versions, resources, raw evidence, artifact identities, unresolved alternatives and one next discriminating action.

## Resources

- [Exact task source excerpts](references/source-excerpts.json)
- [Task source reading guide](references/source-notes.md)
- [Physical study record](templates/study-record.json)
- [Physical model and error budget](templates/physical-model.json)
