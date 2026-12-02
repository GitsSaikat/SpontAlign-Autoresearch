---
name: sa-qkd-form-discriminating-hypotheses
description: "Use when you need to turn a QKD observation into falsifiable explanations and informative comparisons."
---

# Form discriminating QKD hypotheses

## Inputs and scope

Unexpected rate, noise, distance, leakage, or latency observation and its provenance. Read [the QKD scientific contract](references/qkd-scientific-contract.md) and [shared research contract](references/research-contract.md). Recover prior choices and infer routine defaults; ask only for indispensable missing intent, access, or authorization.

Select the documented operations and supplied mathematical foundations needed for this task. Complete the supported subproblem before extending the study.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Describe the observation in measured units without accepting the proposed mechanism.
2. Construct alternatives involving physical noise, finite-size effects, calibration, optimization, and information access.
3. Derive a contrasting prediction for each explanation and identify which quantities are observable.
4. Choose interventions that keep trust assumptions and security accounting comparable; include a null and a diagnostic counterexample.
5. Rank studies by expected ability to change the conclusion per unit compute or laboratory cost. Lock the first study and update explanations after its result.

## Checks and failure handling

- A higher optimized rate can reflect weaker assumptions rather than a physical improvement.
- Correlation between parameters does not establish a causal mechanism.
- Preserve counterexamples, failed invariants, aborts, and inconclusive outcomes. Diagnose a minimal case within the retry budget before making downstream claims.

## Deliverable

Competing hypotheses, distinguishing predictions, prioritized experiment, and a rule for revising beliefs. Separate observations/proofs, interpretation, proposed work, and unresolved assumptions. Record the next scientific decision.

## Resources

- [Task-local exact source excerpts](references/source-excerpts.json)
- [Source reading guide](references/source-notes.md)
- [Scientific study record](templates/study-record.json)
