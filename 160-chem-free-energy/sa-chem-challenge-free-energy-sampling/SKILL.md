---
name: sa-chem-challenge-free-energy-sampling
description: "Use when you need to test whether an apparent free-energy result survives consequential sampling failures."
---

# Challenge free-energy sampling

## Inputs and scope

Recover the chemical question, system/state definitions, physical conditions, existing evidence, code/data and resource budget. Infer routine defaults and record assumptions; ask only for indispensable intent, access or authorization. Read [the chemistry scientific contract](references/chem-scientific-contract.md), [shared execution contract](references/research-contract.md) and [method decision card](references/method-decision-card.md). Define the explanation or scientific decision this work could change.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Recover selected result, all protocol/candidate searches, trajectories and state identities.
2. Inspect bottlenecks, overlap, equilibration, hysteresis and independent-start disagreement.
3. Choose one bounded diagnostic targeting the dominant unresolved sampling failure.
4. Compare observable changes with sampling uncertainty without discarding unfavorable runs.
5. Stop at the declared budget and report unresolved estimates rather than averaging away nonconvergence.

## Checks and failure handling

- Agreement among correlated windows or estimators using the same samples is not independent validation.
- Verify a tiny supported case before scaling. Declare time, memory, candidate and precision caps; permit at most two diagnosed retries per new configuration within the total budget. Retain failed, adverse and inconclusive outcomes and protocol amendments.
- Separate chemical identity/conventions, source/API correctness, numerical verification, sampling, physical-model adequacy and independent experimental confirmation. Preserve preparation-level replication and the uncertainty attached to the actual claim.

## Deliverable

An adversarial sampling audit and next discriminating calculation. Save actual commands, versions, resources, raw evidence, artifact identities, uncertainty, unresolved alternatives and one next discriminating action.

## Resources

- [Exact task source excerpts](references/source-excerpts.json)
- [Task source reading guide](references/source-notes.md)
- [Chemical study record](templates/study-record.json)
- [Chemical model and measurement record](templates/chemical-model.json)
