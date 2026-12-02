---
name: sa-chem-study-chemical-speciation
description: "Use when you need to evaluate how coupled equilibria change chemical state and observables."
---

# Study chemical speciation

## Inputs and scope

Recover the chemical question, system/state definitions, physical conditions, existing evidence, code/data and resource budget. Infer routine defaults and record assumptions; ask only for indispensable intent, access or authorization. Read [the chemistry scientific contract](references/chem-scientific-contract.md), [shared execution contract](references/research-contract.md) and [method decision card](references/method-decision-card.md). Define the explanation or scientific decision this work could change.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Define species, phases, total balances, charge balance, temperature and the target observable.
2. Write equilibrium/activity relations with consistent constants and standard states.
3. Check identifiability and required equilibrium parameters before choosing a documented numerical implementation.
4. Verify balances, limiting cases and alternate roots on a tiny supported model.
5. Propagate constant/measurement uncertainty and derive an orthogonal prediction distinguishing speciation from intrinsic activity.

## Checks and failure handling

- An effective rate or spectrum can change through speciation without changing an elementary mechanism. The archive may not contain a complete specialized speciation solver.
- Verify a tiny supported case before scaling. Declare time, memory, candidate and precision caps; permit at most two diagnosed retries per new configuration within the total budget. Retain failed, adverse and inconclusive outcomes and protocol amendments.
- Separate chemical identity/conventions, source/API correctness, numerical verification, sampling, physical-model adequacy and independent experimental confirmation. Preserve preparation-level replication and the uncertainty attached to the actual claim.

## Deliverable

An explicitly defined speciation model, conservation checks and supported prediction. Save actual commands, versions, resources, raw evidence, artifact identities, uncertainty, unresolved alternatives and one next discriminating action.

## Resources

- [Exact task source excerpts](references/source-excerpts.json)
- [Task source reading guide](references/source-notes.md)
- [Chemical study record](templates/study-record.json)
- [Chemical model and measurement record](templates/chemical-model.json)
