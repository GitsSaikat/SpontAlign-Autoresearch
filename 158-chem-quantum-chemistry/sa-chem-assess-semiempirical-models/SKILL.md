---
name: sa-chem-assess-semiempirical-models
description: "Use when you need to use approximate electronic methods within verified chemical regimes."
---

# Assess semiempirical chemical models

## Inputs and scope

Recover the chemical question, system/state definitions, physical conditions, existing evidence, code/data and resource budget. Infer routine defaults and record assumptions; ask only for indispensable intent, access or authorization. Read [the chemistry scientific contract](references/chem-scientific-contract.md), [shared execution contract](references/research-contract.md) and [method decision card](references/method-decision-card.md). Define the explanation or scientific decision this work could change.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Define the observable, species/charge/spin range and intended screening or explanatory use.
2. Inspect supported Hamiltonians, parameter coverage, environment and interface conventions.
3. Check a tiny documented case and compare representative chemical states against a justified reference.
4. Assess geometry, energy ordering and gradient sensitivity where they influence decisions.
5. Report a conditional screening result and escalate consequential unresolved cases to stronger evidence.

## Checks and failure handling

- A fast model ranking is not a validated mechanism or reliable accuracy estimate outside its parameter domain.
- Verify a tiny supported case before scaling. Declare time, memory, candidate and precision caps; permit at most two diagnosed retries per new configuration within the total budget. Retain failed, adverse and inconclusive outcomes and protocol amendments.
- Separate chemical identity/conventions, source/API correctness, numerical verification, sampling, physical-model adequacy and independent experimental confirmation. Preserve preparation-level replication and the uncertainty attached to the actual claim.

## Deliverable

An approximation-domain assessment and reference comparison. Save actual commands, versions, resources, raw evidence, artifact identities, uncertainty, unresolved alternatives and one next discriminating action.

## Resources

- [Exact task source excerpts](references/source-excerpts.json)
- [Task source reading guide](references/source-notes.md)
- [Chemical study record](templates/study-record.json)
- [Chemical model and measurement record](templates/chemical-model.json)
