---
name: sa-phy-solve-physical-linear-systems
description: "Use when you need to solve discretized physical equations with justified numerical diagnostics."
---

# Solve physical linear systems

## Inputs and scope

Recover the physical question, existing evidence, models, available code/data and resource budget. Infer routine defaults and record assumptions; ask only for indispensable intent, access or authorization. Read [the physics scientific contract](references/phy-scientific-contract.md), [shared execution contract](references/research-contract.md) and [method decision card](references/method-decision-card.md). Define which explanation or scientific decision this work could change.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Define matrix/operator, units, boundary constraints, null spaces and solution norm.
2. Choose a supported direct or iterative method and preconditioner matched to structure and conditioning.
3. Check a tiny independently solved system including singular or constrained cases where relevant.
4. Record residual definitions, convergence reason and sensitivity to scaling and tolerances.
5. Separate algebraic error from discretization and model error before physical interpretation.

## Checks and failure handling

- A small residual can coexist with a large solution error in an ill-conditioned system. Legacy PETSc examples require installed-API verification.
- Verify a tiny supported case before scaling. Declare time, memory, candidate and numerical budgets; allow at most two diagnosed retries per new configuration. Retain failed, adverse and inconclusive results and record amendments.
- Separate source/API correctness, numerical verification, physical-model adequacy and independent experimental confirmation. Check units, conventions, relevant limits and the uncertainty attached to the claim.

## Deliverable

A solver record with residual, conditioning and reference evidence. Save actual commands, versions, resources, raw evidence, artifact identities, unresolved alternatives and one next discriminating action.

## Resources

- [Exact task source excerpts](references/source-excerpts.json)
- [Task source reading guide](references/source-notes.md)
- [Physical study record](templates/study-record.json)
- [Physical model and error budget](templates/physical-model.json)
