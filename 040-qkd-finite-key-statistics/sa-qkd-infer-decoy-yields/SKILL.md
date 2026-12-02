---
name: sa-qkd-infer-decoy-yields
description: "Use when you need to bound single-photon yields and errors from finite decoy observations."
---

# Infer decoy-state yields

## Inputs and scope

Per-intensity/basis pulses, detections, errors, source intensity uncertainty, and decoy theorem. Read [the QKD scientific contract](references/qkd-scientific-contract.md) and [shared research contract](references/research-contract.md). Recover prior choices and infer routine defaults; ask only for indispensable missing intent, access, or authorization.

Select the documented operations and supplied mathematical foundations needed for this task. Complete the supported subproblem before extending the study.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Validate mutually exclusive count partitions, intensities/probabilities, phase randomization, and shared photon-number yield assumptions.
2. Construct proof-compatible gain/error intervals and allocate simultaneous failure probabilities.
3. Form analytic or LP constraints with positivity and explicit photon-tail corrections.
4. Check feasibility and bound direction against synthetic known yields and zero/high-loss cases.
5. Carry conservative single-photon/phase-error bounds into a separate final key calculation; diagnose infeasibility without relaxing constraints to improve the rate.

## Checks and failure handling

- Source distinguishability can invalidate common-yield constraints.
- Optimization over noisy data needs declared treatment of selection and confidence regions.
- Preserve counterexamples, failed invariants, aborts, and inconclusive outcomes. Diagnose a minimal case within the retry budget before making downstream claims.

## Deliverable

Decoy count audit, certified constraints, yield/error bounds, and failure witnesses. Separate observations/proofs, interpretation, proposed work, and unresolved assumptions. Record the next scientific decision.

## Resources

- [Task-local exact source excerpts](references/source-excerpts.json)
- [Source reading guide](references/source-notes.md)
- [Scientific study record](templates/study-record.json)
