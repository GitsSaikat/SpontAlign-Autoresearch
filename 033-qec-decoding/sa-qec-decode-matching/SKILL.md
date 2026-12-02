---
name: sa-qec-decode-matching
description: "Use when you need to implement and diagnose PyMatching decoding under its model assumptions."
---

# Decode with minimum-weight matching

## Inputs and scope

Check matrix or DEM, error priors, detector ordering, boundary conventions, and target logical observables. Read [the QEC scientific contract](references/qec-scientific-contract.md) and [shared research contract](references/research-contract.md). Recover existing choices and infer ordinary defaults; ask only for indispensable scientific intent, access, or consequential authorization.

Select the documented operations and supplied mathematical foundations needed for this task. Complete the supported subproblem before extending the study.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Check graphlike applicability and distinguish matching optimality in its objective from maximum-likelihood logical-class decoding.
2. Build the matching model from verified priors/weights and preserve fault/logical ID mapping.
3. Test zero syndrome and asymmetric injected faults against a tiny exhaustive reference.
4. Decode identical held-out detector samples for all compared methods and assess residual logical observables.
5. Profile construction, single-shot, batch, and memory costs separately and diagnose failures by syndrome/fault type.

## Checks and failure handling

- Satisfying H times correction equals syndrome is necessary but not sufficient for logical success.
- Preserve correlations/approximations explicitly; do not advertise universal optimal QEC decoding from a matching solution.
- Preserve failed invariants and counterexamples. Diagnose the smallest suspect case within the retry budget; do not use invalid or missing outputs to support a claim.

## Deliverable

Matching/weight contract, reference cases, logical-failure results, and measured runtime profile. Separate actual measurements/proofs, exploratory interpretation, and proposed work. State remaining uncertainty and the next scientific decision.

## Resources

- [Source reading guide](references/source-notes.md)
- [Task-local source excerpts](references/source-excerpts.json)
- [Scientific study record](templates/study-record.json)
