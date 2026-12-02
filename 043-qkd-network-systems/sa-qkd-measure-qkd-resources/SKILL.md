---
name: sa-qkd-measure-qkd-resources
description: "Use when you need to compare end-to-end QKD yield, latency, computation, and reliability at matched security."
---

# Measure QKD resources and bottlenecks

## Inputs and scope

Physical generation, postprocessing, authentication, network logs, and denominator definitions. Read [the QKD scientific contract](references/qkd-scientific-contract.md) and [shared research contract](references/research-contract.md). Recover prior choices and infer routine defaults; ask only for indispensable missing intent, access, or authorization.

Select the documented operations and supplied mathematical foundations needed for this task. Complete the supported subproblem before extending the study.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Trace emitted pulses to usable secret bits through detections, sifting, estimation, reconciliation, verification, amplification, authentication, and application delivery.
2. Report gross/net and conditional/unconditional rates, finite-block latency, abort probability, and security target together.
3. Separate offline solver cost, online DSP/reconciliation time, classical traffic, memory, and hardware constraints.
4. Identify bottlenecks using measured stage times and controlled ablations, including loss/noise and load.
5. Confirm the proposed optimization under matched trust, failure budgets, and resource accounting; retain unfavorable conditions.

## Checks and failure handling

- Bits per pulse cannot be compared directly to bits per accepted block or second.
- Faster classical processing cannot overcome an invalid or zero secret-length bound.
- Preserve counterexamples, failed invariants, aborts, and inconclusive outcomes. Diagnose a minimal case within the retry budget before making downstream claims.

## Deliverable

Stage-wise resource/yield ledger, bottleneck explanation, and fair confirmed-or-inconclusive comparison. Separate observations/proofs, interpretation, proposed work, and unresolved assumptions. Record the next scientific decision.

## Resources

- [Task-local exact source excerpts](references/source-excerpts.json)
- [Source reading guide](references/source-notes.md)
- [Scientific study record](templates/study-record.json)
