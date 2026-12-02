---
name: sa-phy-preserve-ragged-event-data
description: "Use when you need to maintain event meaning through nested arrays and ROOT interoperability."
---

# Preserve ragged physical event data

## Inputs and scope

Recover the physical question, existing evidence, models, available code/data and resource budget. Infer routine defaults and record assumptions; ask only for indispensable intent, access or authorization. Read [the physics scientific contract](references/phy-scientific-contract.md), [shared execution contract](references/research-contract.md) and [method decision card](references/method-decision-card.md). Define which explanation or scientific decision this work could change.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Define event/object keys, nested structure, field units, masks and expected schema.
2. Inspect branch interpretation and array broadcasting/axis semantics on a tiny event sample.
3. Validate slicing, reductions, flattening and selections without changing event weights or identities.
4. Round-trip supported formats and compare values, missingness, precision and counts.
5. Chunk or parallelize only after semantic equivalence is checked and freeze the analysis snapshot.

## Checks and failure handling

- Flattening or broadcasting can silently change the unit of analysis. Uproot I/O does not execute ROOT statistical analysis.
- Verify a tiny supported case before scaling. Declare time, memory, candidate and numerical budgets; allow at most two diagnosed retries per new configuration. Retain failed, adverse and inconclusive results and record amendments.
- Separate source/API correctness, numerical verification, physical-model adequacy and independent experimental confirmation. Check units, conventions, relevant limits and the uncertainty attached to the claim.

## Deliverable

A schema/round-trip audit and replayable event-data preparation. Save actual commands, versions, resources, raw evidence, artifact identities, unresolved alternatives and one next discriminating action.

## Resources

- [Exact task source excerpts](references/source-excerpts.json)
- [Task source reading guide](references/source-notes.md)
- [Physical study record](templates/study-record.json)
- [Physical model and error budget](templates/physical-model.json)
