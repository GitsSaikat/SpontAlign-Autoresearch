---
name: sa-qkd-confirm-qkd-findings
description: "Use when you need to test a selected QKD result using fresh data and frozen scientific assumptions."
---

# Confirm QKD findings prospectively

## Inputs and scope

Exploratory result, frozen candidate/baseline, uncertainty or proof claim, and confirmation budget. Read [the QKD scientific contract](references/qkd-scientific-contract.md) and [shared research contract](references/research-contract.md). Recover prior choices and infer routine defaults; ask only for indispensable missing intent, access, or authorization.

Select the documented operations and supplied mathematical foundations needed for this task. Complete the supported subproblem before extending the study.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Separate exploration/tuning/calibration data from fresh confirmation and freeze code, settings, theorem, and claim gate.
2. Recompute proof applicability and units before collecting or simulating new data.
3. Prespecify the sampling/replication design, comparison, epsilon budget where relevant, stop, and failure handling.
4. Execute once within authorized scope, recording every abort/failure and environmental deviation.
5. Conclude pass, inconclusive, or failed at the locked scope; do not tune on confirmation outcomes and relabel them fresh.

## Checks and failure handling

- Rerunning until success invalidates a one-shot confirmation claim.
- Fresh seeds in an incorrect simulator do not establish hardware security.
- Preserve counterexamples, failed invariants, aborts, and inconclusive outcomes. Diagnose a minimal case within the retry budget before making downstream claims.

## Deliverable

Confirmation lock, actual data or proof checks, decision, deviations, and immutable handoff. Separate observations/proofs, interpretation, proposed work, and unresolved assumptions. Record the next scientific decision.

## Resources

- [Task-local exact source excerpts](references/source-excerpts.json)
- [Source reading guide](references/source-notes.md)
- [Scientific study record](templates/study-record.json)
