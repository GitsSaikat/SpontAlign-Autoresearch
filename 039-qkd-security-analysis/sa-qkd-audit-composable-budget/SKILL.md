---
name: sa-qkd-audit-composable-budget
description: "Use when you need to verify correctness, secrecy, abort, and authentication accounting across QKD blocks."
---

# Audit composable QKD budgets

## Inputs and scope

Selected security theorem, epsilon allocations, transcript leakage, and key consumption. Read [the QKD scientific contract](references/qkd-scientific-contract.md) and [shared research contract](references/research-contract.md). Recover prior choices and infer routine defaults; ask only for indispensable missing intent, access, or authorization.

Select the documented operations and supplied mathematical foundations needed for this task. Complete the supported subproblem before extending the study.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Name the security definition for each failure parameter and the exact composition rule.
2. Trace parameter estimation, entropy smoothing, verification, privacy amplification, and authentication contributions through the proof.
3. Distinguish conditional accepted-key correctness from weighted/abort-aware secrecy definitions where the theorem requires it.
4. Account for repeated sessions and initial/authentication key consumption, with key-recycling claims separately justified.
5. Recompute a conservative final length and net yield; abort on unsupported assumptions rather than flooring an invalid intermediate result into a security claim.

## Checks and failure handling

- An epsilon ledger cannot repair an inapplicable theorem.
- Agreement of Alice and Bob keys is correctness evidence and does not establish secrecy.
- Preserve counterexamples, failed invariants, aborts, and inconclusive outcomes. Diagnose a minimal case within the retry budget before making downstream claims.

## Deliverable

Theorem-linked epsilon/leakage ledger, abort rule, key-consumption budget, and security claim limits. Separate observations/proofs, interpretation, proposed work, and unresolved assumptions. Record the next scientific decision.

## Resources

- [Task-local exact source excerpts](references/source-excerpts.json)
- [Source reading guide](references/source-notes.md)
- [Scientific study record](templates/study-record.json)
