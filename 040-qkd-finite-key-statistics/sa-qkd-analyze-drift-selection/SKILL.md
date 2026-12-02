---
name: sa-qkd-analyze-drift-selection
description: "Use when you need to detect calibration drift, nonstationarity, and biased acceptance that alter QKD inference."
---

# Analyze drift and selection in QKD

## Inputs and scope

Time-indexed counts/calibrations, selection rules, and security/performance estimand. Read [the QKD scientific contract](references/qkd-scientific-contract.md) and [shared research contract](references/research-contract.md). Recover prior choices and infer routine defaults; ask only for indispensable missing intent, access, or authorization.

Select the documented operations and supplied mathematical foundations needed for this task. Complete the supported subproblem before extending the study.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Plot or tabulate chronological basis/intensity counts, losses, QBER/excess noise, and acceptance.
2. Check whether the assumed sampling design and stationarity survive dead time, calibration, retries, and discarded blocks.
3. Define a drift-sensitive alternative explanation and a prespecified diagnostic or change-point rule.
4. Use a proof compatible with dependence or bound the mismatch; retain rejected periods rather than silently selecting quiet windows.
5. Confirm the revised model/rule on later held-out periods and account for all consumed resources.

## Checks and failure handling

- Averaging away bursts can hide security-relevant worst-case behavior.
- Repeated peeking and chosen stopping can invalidate a fixed-sample confidence claim.
- Preserve counterexamples, failed invariants, aborts, and inconclusive outcomes. Diagnose a minimal case within the retry budget before making downstream claims.

## Deliverable

Chronological evidence, selection audit, revised inference assumptions, and fresh validation plan. Separate observations/proofs, interpretation, proposed work, and unresolved assumptions. Record the next scientific decision.

## Resources

- [Task-local exact source excerpts](references/source-excerpts.json)
- [Source reading guide](references/source-notes.md)
- [Scientific study record](templates/study-record.json)
