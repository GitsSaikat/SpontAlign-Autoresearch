---
name: sa-mlt-derive-moment-tail-bounds
description: "Use when you need to derive tail controls from supplied moment and expectation foundations."
---

# Derive moment-based tail bounds

## Inputs and scope

Statistic, sampling process, tail/moment assumptions and desired confidence. Read [the ML/AI theory scientific contract](references/mlt-scientific-contract.md) and [shared research contract](references/research-contract.md). Recover prior decisions and infer routine defaults; ask only for indispensable missing intent, access or authorization.

Select the documented operations and supplied mathematical foundations needed for this task. Complete the supported subproblem before extending the study.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Define the statistic, its domain, distribution and available finite moments.
2. Express the tail event through a nonnegative quantity with a justified moment.
3. Derive the event-probability inequality by integrating the indicator comparison.
4. Apply the resulting bound to a fixed statistic and track all constants and thresholds.
5. Check finite-distribution equality cases and verify the decisive expectation identities.

## Checks and failure handling

- Verify measurability and the required finite moment.
- Keep a fixed-statistic statement separate from sample-selected or uniform claims.

## Deliverable

A moment-based inequality, exact assumptions and finite-distribution checks. Record the executed evidence and next scientific decision.

## Resources

- [Task-local exact source excerpts](references/source-excerpts.json)
- [Source reading guide](references/source-notes.md)
- [Scientific study record](templates/study-record.json)
