---
name: sa-cc-solve-cost-recurrences
description: "Use when you need to derive asymptotic bounds from a recurrence justified by algorithm semantics."
---

# Solve and validate cost recurrences

## Inputs and scope

Recursive algorithm, recurrence candidate, base cases and size measure. Read [the complexity scientific contract](references/cc-scientific-contract.md) and [shared research contract](references/research-contract.md). Recover existing decisions; infer routine defaults and ask only for indispensable missing intent, access or authorization.

Select the documented operations and supplied mathematical foundations needed for this task. Complete the supported subproblem before extending the study.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Derive the recurrence from actual subcalls, splitting, preprocessing and combination costs.
2. Establish base cases, rounding conventions and valid subproblem sizes.
3. Choose substitution, recursion-tree, generating-function or an applicable recurrence theorem; check its hypotheses rather than invoking its name alone.
4. Prove an upper bound and independently investigate a matching lower bound.
5. Evaluate exact small cases and adversarial unbalanced splits, then connect the recurrence result back to the program.

## Checks and failure handling

- A solved recurrence is irrelevant if it does not bound the real execution.
- Do not apply a balanced divide-and-conquer theorem to data-dependent irregular splits without justification.
- Preserve failed proofs, rejected conjectures, counterexamples and unknown outcomes. Diagnose within the recorded retry budget; do not silently weaken the statement.

## Deliverable

A recurrence derivation and proof with constants, thresholds, side conditions and model scope. Separate checked proofs, mathematical arguments, analyzer reports, empirical observations and proposed work. Record the assumptions and next scientific decision.

## Resources

- [Task-local exact source excerpts](references/source-excerpts.json)
- [Source reading guide](references/source-notes.md)
- [Scientific study record](templates/study-record.json)
