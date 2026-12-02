---
name: sa-qec-design-streaming-decoders
description: "Use when you need to evaluate online or sliding-window decoding with temporal constraints."
---

# Design streaming decoder studies

## Inputs and scope

Syndrome rounds, latency budget, allowed lookahead, window/overlap policy, and logical-frame update rules. Read [the QEC scientific contract](references/qec-scientific-contract.md) and [shared research contract](references/research-contract.md). Recover existing choices and infer ordinary defaults; ask only for indispensable scientific intent, access, or consequential authorization.

Select the documented operations and supplied mathematical foundations needed for this task. Complete the supported subproblem before extending the study.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Specify which measurements are available at each decision time and define boundary/flush behavior.
2. Test a short deterministic stream against a full-history reference before introducing noise.
3. Preserve state across windows and check overlapping faults, delayed outcomes, and final-boundary observables.
4. Measure logical quality, memory growth, queue backlog, and latency tails under realistic arrival rates.
5. Compare windows/strategies with the same future-information allowance and report incomplete-stream outcomes.

## Checks and failure handling

- Batch throughput is not online latency or proof of meeting a syndrome-cycle deadline.
- Do not leak future rounds into a causal decoder through preprocessing or evaluation labels.
- Preserve failed invariants and counterexamples. Diagnose the smallest suspect case within the retry budget; do not use invalid or missing outputs to support a claim.

## Deliverable

Temporal access contract, boundary/state tests, and quality-latency-memory scaling results. Separate actual measurements/proofs, exploratory interpretation, and proposed work. State remaining uncertainty and the next scientific decision.

## Resources

- [Source reading guide](references/source-notes.md)
- [Task-local source excerpts](references/source-excerpts.json)
- [Scientific study record](templates/study-record.json)
