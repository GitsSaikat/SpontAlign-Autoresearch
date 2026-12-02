---
name: sa-qkd-verify-key-correctness
description: "Use when you need to design and test key verification with a quantified failure budget."
---

# Verify reconciled QKD correctness

## Inputs and scope

Reconciled keys in a synthetic/authorized environment, verification family, tags, and epsilon target. Read [the QKD scientific contract](references/qkd-scientific-contract.md) and [shared research contract](references/research-contract.md). Recover prior choices and infer routine defaults; ask only for indispensable missing intent, access, or authorization.

Select the documented operations and supplied mathematical foundations needed for this task. Complete the supported subproblem before extending the study.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Specify equality testing, tag generation, seed independence, authenticated transport, and allowed failure probability.
2. Check the chosen universal family theorem and allocate tag length/failure budget accordingly.
3. Test identical strings, single-bit differences, length/order mismatches, and deliberately colliding small fixtures.
4. Treat acceptance as probabilistic correctness, deduct disclosed verification information where required, and abort on failure.
5. Record outcomes and public metadata while excluding real key bits from logs and shareable artifacts.

## Checks and failure handling

- A passing parity check is weaker than key equality verification.
- Reusing an unproved fixed hash does not inherit a universal-hashing collision bound.
- Preserve counterexamples, failed invariants, aborts, and inconclusive outcomes. Diagnose a minimal case within the retry budget before making downstream claims.

## Deliverable

Verification protocol, known-answer tests, epsilon/leakage ledger, and abort policy. Separate observations/proofs, interpretation, proposed work, and unresolved assumptions. Record the next scientific decision.

## Resources

- [Task-local exact source excerpts](references/source-excerpts.json)
- [Source reading guide](references/source-notes.md)
- [Scientific study record](templates/study-record.json)
