---
name: sa-qkd-optimize-qkd-parameters
description: "Use when you need to search intensities, basis probabilities, block sizes, or modulation under fixed scientific constraints."
---

# Optimize QKD parameters fairly

## Inputs and scope

Parameter domain, rate/security evaluator, hardware bounds, comparator, and compute budget. Read [the QKD scientific contract](references/qkd-scientific-contract.md) and [shared research contract](references/research-contract.md). Recover prior choices and infer routine defaults; ask only for indispensable missing intent, access, or authorization.

Select the documented operations and supplied mathematical foundations needed for this task. Complete the supported subproblem before extending the study.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Fix proof assumptions, units, feasible domain, and objective including aborts and costs.
2. Validate evaluator limits and rejection behavior before optimization; distinguish design-model search from inference on measured data.
3. Use bounded coarse search or supported TNO optimization with multiple starts only when justified.
4. Retain all candidates and infeasible calls; freeze the chosen candidate before stricter security reevaluation and fresh experimental validation.
5. Compare against a tuned baseline at equal trust/resources and analyze sensitivity near the optimum.

## Checks and failure handling

- Selecting a favorable noisy estimate is not a confirmed improvement.
- Report optimizer termination and feasibility; a boundary solution may reveal a model defect.
- Preserve counterexamples, failed invariants, aborts, and inconclusive outcomes. Diagnose a minimal case within the retry budget before making downstream claims.

## Deliverable

Search record, frozen candidate, independently reevaluated bounds, baseline comparison, and robustness region. Separate observations/proofs, interpretation, proposed work, and unresolved assumptions. Record the next scientific decision.

## Resources

- [Task-local exact source excerpts](references/source-excerpts.json)
- [Source reading guide](references/source-notes.md)
- [Scientific study record](templates/study-record.json)
