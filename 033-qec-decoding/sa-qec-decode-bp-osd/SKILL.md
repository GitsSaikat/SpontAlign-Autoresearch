---
name: sa-qec-decode-bp-osd
description: "Use when you need to evaluate BP plus ordered-statistics decoding for a quantum code or compatible detector model."
---

# Decode with belief propagation and OSD

## Inputs and scope

Parity constraints, logical checks, channel priors, BP schedule, OSD method/order, and latency budget. Read [the QEC scientific contract](references/qec-scientific-contract.md) and [shared research contract](references/research-contract.md). Recover existing choices and infer ordinary defaults; ask only for indispensable scientific intent, access, or consequential authorization.

Select the documented operations and supplied mathematical foundations needed for this task. Complete the supported subproblem before extending the study.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Verify matrix, syndrome, correction, and logical-observable conventions on tiny cases.
2. Record BP rule, iteration limit, damping/scaling where supported, scheduling, and OSD fallback settings.
3. Compare BP alone and BP+OSD using identical data and priors; track convergence, fallback frequency, and residual syndromes.
4. Count logical failures separately from syndrome repair and measure latency tails and reprocessing cost.
5. Tune on development tasks, freeze the decoder, and confirm across declared sizes/noise regimes.

## Checks and failure handling

- A zero residual syndrome does not establish correction to the original logical class.
- OSD search order can change cost substantially; do not compare orders at unequal undeclared budgets.
- Preserve failed invariants and counterexamples. Diagnose the smallest suspect case within the retry budget; do not use invalid or missing outputs to support a claim.

## Deliverable

Version-matched BP/OSD recipe, residual/logical diagnostics, and matched performance/resource comparison. Separate actual measurements/proofs, exploratory interpretation, and proposed work. State remaining uncertainty and the next scientific decision.

## Resources

- [Source reading guide](references/source-notes.md)
- [Task-local source excerpts](references/source-excerpts.json)
- [Scientific study record](templates/study-record.json)
