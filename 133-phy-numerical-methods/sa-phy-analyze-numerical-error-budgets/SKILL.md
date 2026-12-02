---
name: sa-phy-analyze-numerical-error-budgets
description: "Use when you need to separate numerical error sources before physical claims."
---

# Analyze numerical error budgets

## Inputs and scope

Recover the physical question, existing evidence, models, available code/data and resource budget. Infer routine defaults and record assumptions; ask only for indispensable intent, access or authorization. Read [the physics scientific contract](references/phy-scientific-contract.md), [shared execution contract](references/research-contract.md) and [method decision card](references/method-decision-card.md). Define which explanation or scientific decision this work could change.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. List algebraic, mesh/basis, time, domain, quadrature, stochastic and arithmetic errors for the observable.
2. Choose independent refinements that isolate dominant terms and fix physical inputs.
3. Compare known-answer and manufactured cases using declared norms and units.
4. Use asymptotic extrapolation only after checking its assumptions and retain nonmonotone or nonconvergent cases.
5. Allocate compute so numerical uncertainty is meaningfully below the claimed physical effect or report it unresolved.

## Checks and failure handling

- A finest-grid difference is evidence of sensitivity, not automatically a calibrated error bar. Solver and discretization tolerances are not interchangeable.
- Verify a tiny supported case before scaling. Declare time, memory, candidate and numerical budgets; allow at most two diagnosed retries per new configuration. Retain failed, adverse and inconclusive results and record amendments.
- Separate source/API correctness, numerical verification, physical-model adequacy and independent experimental confirmation. Check units, conventions, relevant limits and the uncertainty attached to the claim.

## Deliverable

An observable-level error budget and claim-resolution decision. Save actual commands, versions, resources, raw evidence, artifact identities, unresolved alternatives and one next discriminating action.

## Resources

- [Exact task source excerpts](references/source-excerpts.json)
- [Task source reading guide](references/source-notes.md)
- [Physical study record](templates/study-record.json)
- [Physical model and error budget](templates/physical-model.json)
