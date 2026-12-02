---
name: sa-chem-compare-chemical-structure-hypotheses
description: "Use when you need to combine independent chemical evidence without overstating structural certainty."
---

# Compare chemical structure hypotheses

## Inputs and scope

Recover the chemical question, system/state definitions, physical conditions, existing evidence, code/data and resource budget. Infer routine defaults and record assumptions; ask only for indispensable intent, access or authorization. Read [the chemistry scientific contract](references/chem-scientific-contract.md), [shared execution contract](references/research-contract.md) and [method decision card](references/method-decision-card.md). Define the explanation or scientific decision this work could change.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Enumerate candidate connectivity, stereochemistry, tautomer/speciation and mixture explanations.
2. Map each spectral, compositional or computational observation to its discrimination and nuisance assumptions.
3. Check consistency across orthogonal measurements without counting shared processing/library evidence twice.
4. Identify the smallest additional observation that distinguishes the remaining candidates.
5. Report a supported assignment or explicit ambiguity rather than presenting the preferred drawing as established fact.

## Checks and failure handling

- Agreement with several correlated predictions is not equivalent to independent structural confirmation.
- Verify a tiny supported case before scaling. Declare time, memory, candidate and precision caps; permit at most two diagnosed retries per new configuration within the total budget. Retain failed, adverse and inconclusive outcomes and protocol amendments.
- Separate chemical identity/conventions, source/API correctness, numerical verification, sampling, physical-model adequacy and independent experimental confirmation. Preserve preparation-level replication and the uncertainty attached to the actual claim.

## Deliverable

A candidate/evidence matrix and decisive next measurement. Save actual commands, versions, resources, raw evidence, artifact identities, uncertainty, unresolved alternatives and one next discriminating action.

## Resources

- [Exact task source excerpts](references/source-excerpts.json)
- [Task source reading guide](references/source-notes.md)
- [Chemical study record](templates/study-record.json)
- [Chemical model and measurement record](templates/chemical-model.json)
