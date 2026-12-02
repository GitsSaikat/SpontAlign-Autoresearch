---
name: sa-cc-analyze-approximation-costs
description: "Use when you need to connect accuracy guarantees with encoded input size and computational cost."
---

# Analyze approximation and numerical complexity

## Inputs and scope

Optimization/numerical problem, tolerance, representation and candidate approximation method. Read [the complexity scientific contract](references/cc-scientific-contract.md) and [shared research contract](references/research-contract.md). Recover existing decisions; infer routine defaults and ask only for indispensable missing intent, access or authorization.

Select the documented operations and supplied mathematical foundations needed for this task. Complete the supported subproblem before extending the study.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Specify solution feasibility, objective, approximation ratio or additive error and numeric conditioning.
2. Keep epsilon, confidence and condition parameters explicit in the runtime.
3. Bound precision, arithmetic and output encoding costs, including oracle access.
4. Check whether polynomial dependence is on epsilon inverse or logarithmic precision and classify only after verifying the relevant definition.
5. Challenge degenerate objectives, ill-conditioned instances and exact-versus-approximate reductions using additional primary theory where required.

## Checks and failure handling

- An optimization heuristic score is not a proved approximation guarantee.
- An exact-problem hardness result does not automatically transfer to every approximation regime.
- Preserve failed proofs, rejected conjectures, counterexamples and unknown outcomes. Diagnose within the recorded retry budget; do not silently weaken the statement.

## Deliverable

A joint accuracy/cost theorem or evidence map with precision and conditioning assumptions. Separate checked proofs, mathematical arguments, analyzer reports, empirical observations and proposed work. Record the assumptions and next scientific decision.

## Resources

- [Task-local exact source excerpts](references/source-excerpts.json)
- [Source reading guide](references/source-notes.md)
- [Scientific study record](templates/study-record.json)
