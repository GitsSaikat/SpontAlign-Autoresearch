---
name: sa-mlt-design-convergence-potentials
description: "Use when you need to find and justify a Lyapunov or estimate-sequence structure for an iterative method."
---

# Design optimization potentials

## Inputs and scope

Algorithm, available one-step inequalities, target rate and admissible problem class. Read [the ML/AI theory scientific contract](references/mlt-scientific-contract.md) and [shared research contract](references/research-contract.md). Recover prior decisions and infer routine defaults; ask only for indispensable missing intent, access or authorization.

Select the documented operations and supplied mathematical foundations needed for this task. Complete the supported subproblem before extending the study.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Choose quantities that capture function gap, distance, momentum or constraints.
2. Propose a weighted potential and state nonnegativity/coercivity requirements.
3. Combine valid inequalities to derive monotonicity or a controlled recursion.
4. Use small-horizon symbolic/PEP exploration to propose coefficients, then derive an exact all-iteration rule.
5. Telescope with initial terms and challenge degenerate or adversarial objectives.

## Checks and failure handling

- Coefficients fitted for finitely many horizons do not establish a general schedule.
- A vanishing potential must actually control the claimed observable.
- Preserve rejected conjectures, failed proofs, counterexamples and inconclusive runs. Diagnose within budget and record statement or assumption changes explicitly.

## Deliverable

A potential, coefficient conditions, telescoping argument and scoped convergence claim. Separate conjectures, mathematical arguments, symbolic/numerical results, exact certificates and kernel-checked statements. Record the assumptions and next scientific decision.

## Resources

- [Task-local exact source excerpts](references/source-excerpts.json)
- [Source reading guide](references/source-notes.md)
- [Scientific study record](templates/study-record.json)
