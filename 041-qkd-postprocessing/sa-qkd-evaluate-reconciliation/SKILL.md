---
name: sa-qkd-evaluate-reconciliation
description: "Use when you need to compare Cascade, Winnow, or suitable LDPC reconciliation with leakage and failure accounting."
---

# Evaluate QKD reconciliation

## Inputs and scope

Synthetic/authorized correlated bit strings or CV symbols, reconciliation direction, and channel model. Read [the QKD scientific contract](references/qkd-scientific-contract.md) and [shared research contract](references/research-contract.md). Recover prior choices and infer routine defaults; ask only for indispensable missing intent, access, or authorization.

Select the documented operations and supplied mathematical foundations needed for this task. Complete the supported subproblem before extending the study.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Define block size, code/rate, syndrome/interactive messages, iteration budget, and permitted reliability information.
2. Verify a tiny noiseless and known-error case; distinguish actual correction from parity consistency.
3. Compare at matched input statistics and tuning budgets, including frame failures, retries, public leakage, and time.
4. Use exact transcript leakage or a justified bound in the security proof; account for verification separately.
5. Freeze the reconciliation design and confirm on fresh error patterns, including bursts or low-SNR regimes where relevant.

## Checks and failure handling

- Lower decoder error alone may produce fewer final secret bits if leakage or abort cost rises.
- CV reconciliation efficiency beta requires its stated channel/information convention.
- Preserve counterexamples, failed invariants, aborts, and inconclusive outcomes. Diagnose a minimal case within the retry budget before making downstream claims.

## Deliverable

Reconciliation recipe, frame/correctness results, leakage/resource ledger, and net-key effect. Separate observations/proofs, interpretation, proposed work, and unresolved assumptions. Record the next scientific decision.

## Resources

- [Task-local exact source excerpts](references/source-excerpts.json)
- [Source reading guide](references/source-notes.md)
- [Scientific study record](templates/study-record.json)
