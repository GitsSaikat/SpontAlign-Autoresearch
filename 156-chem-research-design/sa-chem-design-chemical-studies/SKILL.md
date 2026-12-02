---
name: sa-chem-design-chemical-studies
description: "Use when you need to freeze informative chemical experiments or computational comparisons."
---

# Design bounded chemical studies

## Inputs and scope

Recover the chemical question, system/state definitions, physical conditions, existing evidence, code/data and resource budget. Infer routine defaults and record assumptions; ask only for indispensable intent, access or authorization. Read [the chemistry scientific contract](references/chem-scientific-contract.md), [shared execution contract](references/research-contract.md) and [method decision card](references/method-decision-card.md). Define the explanation or scientific decision this work could change.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Define chemical question, independent preparation/run, estimand, primary observable and practical effect scale.
2. Choose controls, randomization/blocking, sample/candidate family and conditions before confirmation.
3. Assess attainable precision on a tiny design-matched pilot with calibration and model uncertainty included.
4. Freeze exclusions, multiplicity, stopping, protected data and explicit time/cost/compute caps.
5. Execute the authorized fixed analysis or deliver a reviewable prospective protocol with all amendments retained.

## Checks and failure handling

- Spectral points, repeated injections, trajectory frames or optimizer seeds do not substitute for independent chemical preparations.
- Verify a tiny supported case before scaling. Declare time, memory, candidate and precision caps; permit at most two diagnosed retries per new configuration within the total budget. Retain failed, adverse and inconclusive outcomes and protocol amendments.
- Separate chemical identity/conventions, source/API correctness, numerical verification, sampling, physical-model adequacy and independent experimental confirmation. Preserve preparation-level replication and the uncertainty attached to the actual claim.

## Deliverable

A prespecified study protocol, pilot record and finite execution plan. Save actual commands, versions, resources, raw evidence, artifact identities, uncertainty, unresolved alternatives and one next discriminating action.

## Resources

- [Exact task source excerpts](references/source-excerpts.json)
- [Task source reading guide](references/source-notes.md)
- [Chemical study record](templates/study-record.json)
- [Chemical model and measurement record](templates/chemical-model.json)
