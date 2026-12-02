---
name: sa-mlt-derive-symbolic-theory-identities
description: "Use when you need to use SymPy to explore algebra calculus and matrix identities with explicit mathematical assumptions."
---

# Derive symbolic theory identities

## Inputs and scope

Expressions, parameter domains, matrix shapes and target lemma. Read [the ML/AI theory scientific contract](references/mlt-scientific-contract.md) and [shared research contract](references/research-contract.md). Recover prior decisions and infer routine defaults; ask only for indispensable missing intent, access or authorization.

Select the documented operations and supplied mathematical foundations needed for this task. Complete the supported subproblem before extending the study.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Create symbols with justified reality, positivity, integrality and commutativity assumptions.
2. Derive expressions using supported differentiation, solving, summation or matrix operations.
3. Retain denominator, branch, convergence and invertibility conditions through simplification.
4. Check exact special cases and validate candidate identities independently.
5. Translate the useful result into a mathematical lemma or formal proof obligation rather than presenting CAS output as kernel checking.

## Checks and failure handling

- SymPy None means unknown, not false.
- Rewriting square roots, logarithms or inverses can change the domain or branch.
- Preserve rejected conjectures, failed proofs, counterexamples and inconclusive runs. Diagnose within budget and record statement or assumption changes explicitly.

## Deliverable

An exact symbolic derivation, assumption ledger and candidate formal lemma. Separate conjectures, mathematical arguments, symbolic/numerical results, exact certificates and kernel-checked statements. Record the assumptions and next scientific decision.

## Resources

- [Task-local exact source excerpts](references/source-excerpts.json)
- [Source reading guide](references/source-notes.md)
- [Scientific study record](templates/study-record.json)
