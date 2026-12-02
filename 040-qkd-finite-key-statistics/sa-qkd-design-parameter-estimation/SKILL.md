---
name: sa-qkd-design-parameter-estimation
description: "Use when you need to choose sampling and confidence methods that support the intended QKD proof."
---

# Design QKD parameter estimation

## Inputs and scope

Counts by basis/intensity/time block, sampling scheme, and proof-required quantities. Read [the QKD scientific contract](references/qkd-scientific-contract.md) and [shared research contract](references/research-contract.md). Recover prior choices and infer routine defaults; ask only for indispensable missing intent, access, or authorization.

Select the documented operations and supplied mathematical foundations needed for this task. Complete the supported subproblem before extending the study.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Identify public test data, retained raw-key data, selection mechanism, and the independent/sampling unit.
2. Derive the likelihood or random-sampling model; distinguish binomial trials, sampling without replacement, drift, and adversarially correlated data.
3. Choose proof-compatible one-sided simultaneous bounds with an allocated failure budget.
4. Test coverage or exact tail calculations on small cases, including zero counts and extreme losses.
5. Feed intervals/regions into the proof and retain counts and rejection events rather than only point estimates.

## Checks and failure handling

- Zero observed errors does not imply zero bit or phase error.
- A same-basis QBER estimate does not automatically bound an unobserved conjugate-basis phase error.
- Preserve counterexamples, failed invariants, aborts, and inconclusive outcomes. Diagnose a minimal case within the retry budget before making downstream claims.

## Deliverable

Sampling specification, raw count table, confidence region, failure allocation, and proof interface. Separate observations/proofs, interpretation, proposed work, and unresolved assumptions. Record the next scientific decision.

## Resources

- [Task-local exact source excerpts](references/source-excerpts.json)
- [Source reading guide](references/source-notes.md)
- [Scientific study record](templates/study-record.json)
