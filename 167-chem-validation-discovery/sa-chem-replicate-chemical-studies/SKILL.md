---
name: sa-chem-replicate-chemical-studies
description: "Use when you need to reproduce chemical analyses and assess independent experimental replication."
---

# Replicate chemical studies

## Inputs and scope

Recover the chemical question, system/state definitions, physical conditions, existing evidence, code/data and resource budget. Infer routine defaults and record assumptions; ask only for indispensable intent, access or authorization. Read [the chemistry scientific contract](references/chem-scientific-contract.md), [shared execution contract](references/research-contract.md) and [method decision card](references/method-decision-card.md). Define the explanation or scientific decision this work could change.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Recover original question, sample/state definitions, data/code, processing, exclusions and environment identities.
2. Reproduce supported computational results before changing conventions or analysis choices.
3. Distinguish reanalysis from new chemical preparations, instruments, laboratories or physical contexts.
4. Execute or plan a frozen independent comparison with matched estimand and transfer assumptions.
5. Retain discrepancies and explain them without silently redefining success.

## Checks and failure handling

- Rerunning the same samples or changing random seeds is not independent chemical replication.
- Verify a tiny supported case before scaling. Declare time, memory, candidate and precision caps; permit at most two diagnosed retries per new configuration within the total budget. Retain failed, adverse and inconclusive outcomes and protocol amendments.
- Separate chemical identity/conventions, source/API correctness, numerical verification, sampling, physical-model adequacy and independent experimental confirmation. Preserve preparation-level replication and the uncertainty attached to the actual claim.

## Deliverable

A reproduction/replication report with discrepancy and transfer analysis. Save actual commands, versions, resources, raw evidence, artifact identities, uncertainty, unresolved alternatives and one next discriminating action.

## Resources

- [Exact task source excerpts](references/source-excerpts.json)
- [Task source reading guide](references/source-notes.md)
- [Chemical study record](templates/study-record.json)
- [Chemical model and measurement record](templates/chemical-model.json)
