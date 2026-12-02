---
name: sa-chem-design-chemical-optimization
description: "Use when you need to select informative chemical experiments under explicit objectives and constraints."
---

# Design chemical optimization studies

## Inputs and scope

Recover the chemical question, system/state definitions, physical conditions, existing evidence, code/data and resource budget. Infer routine defaults and record assumptions; ask only for indispensable intent, access or authorization. Read [the chemistry scientific contract](references/chem-scientific-contract.md), [shared execution contract](references/research-contract.md) and [method decision card](references/method-decision-card.md). Define the explanation or scientific decision this work could change.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Define chemical objectives, feasible variables, cost, uncertainty and acceptable operating constraints.
2. Choose a surrogate and acquisition strategy matched to noisy, constrained or multiobjective observations.
3. Check synthetic known cases, calibration and a simple baseline before proposing experiments.
4. Select a bounded batch for expected learning/improvement and preserve failures and selection history.
5. Deliver a reviewable experiment plan or execute authorized computation; stop at declared decision/resource caps.

## Checks and failure handling

- An optimizer exploits its surrogate assumptions; predicted improvement is not measured chemical success or permission for laboratory action.
- Verify a tiny supported case before scaling. Declare time, memory, candidate and precision caps; permit at most two diagnosed retries per new configuration within the total budget. Retain failed, adverse and inconclusive outcomes and protocol amendments.
- Separate chemical identity/conventions, source/API correctness, numerical verification, sampling, physical-model adequacy and independent experimental confirmation. Preserve preparation-level replication and the uncertainty attached to the actual claim.

## Deliverable

A bounded optimization/design record with uncertainty and next-study rationale. Save actual commands, versions, resources, raw evidence, artifact identities, uncertainty, unresolved alternatives and one next discriminating action.

## Resources

- [Exact task source excerpts](references/source-excerpts.json)
- [Task source reading guide](references/source-notes.md)
- [Chemical study record](templates/study-record.json)
- [Chemical model and measurement record](templates/chemical-model.json)
