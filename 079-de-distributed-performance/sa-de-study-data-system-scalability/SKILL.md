---
name: sa-de-study-data-system-scalability
description: "Use when you need to identify scaling limits and mechanisms using controlled size and concurrency experiments."
---

# Study data-system scalability

## Inputs and scope

Pipeline, growth axes, resource budgets and candidate bottlenecks. Read [the research data engineering scientific contract](references/de-scientific-contract.md) and [shared research contract](references/research-contract.md). Recover prior decisions and infer routine defaults; ask only for indispensable missing intent, access or authorization.

Select the documented operations and supplied mathematical foundations needed for this task. Complete the supported subproblem before extending the study.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Vary data size, key cardinality, skew and worker count as separate axes where possible.
2. Hold result semantics and per-run resource accounting fixed.
3. Measure work, communication, synchronization, memory and failure rates alongside wall time.
4. Compare predicted bottlenecks with observed regimes and challenge alternative explanations.
5. Distinguish finite empirical scaling from asymptotic complexity claims and choose the next discriminating study.

## Checks and failure handling

- More workers can change effective memory as well as parallelism.
- A fitted slope is not proof of asymptotic complexity.
- Preserve rejected conjectures, failed proofs, counterexamples and inconclusive runs. Diagnose within budget and record statement or assumption changes explicitly.

## Deliverable

A scaling study, mechanism assessment and bounded next experiment. Separate source inspection, structural checks, exact reference checks, API smoke tests, external integration and independent scientific confirmation. Record the assumptions and next scientific decision.

## Resources

- [Task-local exact source excerpts](references/source-excerpts.json)
- [Source reading guide](references/source-notes.md)
- [Scientific study record](templates/study-record.json)
