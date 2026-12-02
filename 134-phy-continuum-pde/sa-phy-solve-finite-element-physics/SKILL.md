---
name: sa-phy-solve-finite-element-physics
description: "Use when you need to compare finite-element solutions with verified physical observables."
---

# Solve finite-element physics

## Inputs and scope

Recover the physical question, existing evidence, models, available code/data and resource budget. Infer routine defaults and record assumptions; ask only for indispensable intent, access or authorization. Read [the physics scientific contract](references/phy-scientific-contract.md), [shared execution contract](references/research-contract.md) and [method decision card](references/method-decision-card.md). Define which explanation or scientific decision this work could change.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Choose a compatible finite-element space, quadrature, formulation and boundary implementation.
2. Check a small analytic/manufactured case and preserve exact source-to-equation correspondence.
3. Validate constraints, nonlinear assembly and applicable energy/flux balances.
4. Refine h, p, quadrature and solver tolerance independently while tracking observables.
5. Compare formulations or a readable independent reference before claiming a physical improvement.

## Checks and failure handling

- Energy-norm or residual convergence need not imply that every localized observable is resolved.
- Verify a tiny supported case before scaling. Declare time, memory, candidate and numerical budgets; allow at most two diagnosed retries per new configuration. Retain failed, adverse and inconclusive results and record amendments.
- Separate source/API correctness, numerical verification, physical-model adequacy and independent experimental confirmation. Check units, conventions, relevant limits and the uncertainty attached to the claim.

## Deliverable

A finite-element study with convergence and physical verification evidence. Save actual commands, versions, resources, raw evidence, artifact identities, unresolved alternatives and one next discriminating action.

## Resources

- [Exact task source excerpts](references/source-excerpts.json)
- [Task source reading guide](references/source-notes.md)
- [Physical study record](templates/study-record.json)
- [Physical model and error budget](templates/physical-model.json)
