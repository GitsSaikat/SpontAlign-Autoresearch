---
name: sa-chem-choose-electronic-structure-methods
description: "Use when you need to select quantum-chemical approximations matched to the scientific claim."
---

# Choose electronic-structure methods

## Inputs and scope

Recover the chemical question, system/state definitions, physical conditions, existing evidence, code/data and resource budget. Infer routine defaults and record assumptions; ask only for indispensable intent, access or authorization. Read [the chemistry scientific contract](references/chem-scientific-contract.md), [shared execution contract](references/research-contract.md) and [method decision card](references/method-decision-card.md). Define the explanation or scientific decision this work could change.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Define target observable, relevant energy scale, chemical regime and feasible reference evidence.
2. Assess correlation, relativistic effects, charge/spin, dispersion, environment and basis/ECP needs.
3. Compare a small justified method hierarchy and basis/convergence plan on representative cases.
4. Separate method, basis, numerical and chemical-state errors relative to the claimed effect.
5. Choose the smallest adequate calculation and state unsupported accuracy or transfer assumptions.

## Checks and failure handling

- A larger basis or more expensive method does not automatically repair an inappropriate electronic-state or correlation model.
- Verify a tiny supported case before scaling. Declare time, memory, candidate and precision caps; permit at most two diagnosed retries per new configuration within the total budget. Retain failed, adverse and inconclusive outcomes and protocol amendments.
- Separate chemical identity/conventions, source/API correctness, numerical verification, sampling, physical-model adequacy and independent experimental confirmation. Preserve preparation-level replication and the uncertainty attached to the actual claim.

## Deliverable

A method-choice rationale and observable-level error budget. Save actual commands, versions, resources, raw evidence, artifact identities, uncertainty, unresolved alternatives and one next discriminating action.

## Resources

- [Exact task source excerpts](references/source-excerpts.json)
- [Task source reading guide](references/source-notes.md)
- [Chemical study record](templates/study-record.json)
- [Chemical model and measurement record](templates/chemical-model.json)
