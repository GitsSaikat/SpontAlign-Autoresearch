---
name: sa-mlt-use-smt-for-conjectures
description: "Use when you need to encode supported finite or arithmetic obligations in Z3 and interpret the result correctly."
---

# Use SMT to challenge theory conjectures

## Inputs and scope

Conjecture fragment, domains, side conditions, exact arithmetic and timeout budget. Read [the ML/AI theory scientific contract](references/mlt-scientific-contract.md) and [shared research contract](references/research-contract.md). Recover prior decisions and infer routine defaults; ask only for indispensable missing intent, access or authorization.

Select the documented operations and supplied mathematical foundations needed for this task. Complete the supported subproblem before extending the study.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Encode assumptions and the negated conclusion with correct variable sorts and domain restrictions.
2. Validate the translation on tiny cases and distinguish integers, reals, arrays and bounded encodings.
3. Run a bounded solver call and retain input, version, status, model/core and reason_unknown where available.
4. For sat, independently validate the witness against the original statement; for unsat, state exactly which encoded fragment was established.
5. Reconstruct a formal proof when needed and mark unsupported transcendental or probabilistic reasoning explicitly.

## Checks and failure handling

- Unknown or timeout is inconclusive.
- Unsat under inconsistent assumptions is vacuous; check satisfiability of assumptions separately.
- Preserve rejected conjectures, failed proofs, counterexamples and inconclusive runs. Diagnose within budget and record statement or assumption changes explicitly.

## Deliverable

A solver obligation, validated witness or scoped unsat result, and trust boundary. Separate conjectures, mathematical arguments, symbolic/numerical results, exact certificates and kernel-checked statements. Record the assumptions and next scientific decision.

## Resources

- [Task-local exact source excerpts](references/source-excerpts.json)
- [Source reading guide](references/source-notes.md)
- [Scientific study record](templates/study-record.json)
