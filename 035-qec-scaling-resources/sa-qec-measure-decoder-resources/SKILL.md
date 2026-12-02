---
name: sa-qec-measure-decoder-resources
description: "Use when you need to compare QEC decoding quality, latency, throughput, memory, and hardware requirements."
---

# Measure decoder resources and deadlines

## Inputs and scope

Decoder configurations, representative syndrome workload, hardware, information model, and service deadlines. Read [the QEC scientific contract](references/qec-scientific-contract.md) and [shared research contract](references/research-contract.md). Recover existing choices and infer ordinary defaults; ask only for indispensable scientific intent, access, or consequential authorization.

Select the documented operations and supplied mathematical foundations needed for this task. Complete the supported subproblem before extending the study.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Separate graph/model construction, preprocessing, warmup, per-shot inference, batching, and end-to-end latency.
2. Use the same syndrome instances and logical outcome checks when measuring competing decoders.
3. Measure repeated timings and tail behavior across sizes, rounds, error rates, and difficult syndromes.
4. Include threads, accelerator transfer/synchronization, memory, tuning, and learned-model training costs where relevant.
5. Report quality-resource Pareto tradeoffs and whether deadlines are measured, modeled, or unknown.

## Checks and failure handling

- Do not equate average batched throughput with real-time response.
- Compare performance at declared logical quality; dropping hard cases or postselection changes the task.
- Preserve failed invariants and counterexamples. Diagnose the smallest suspect case within the retry budget; do not use invalid or missing outputs to support a claim.

## Deliverable

Workload/environment manifest, raw timings, failure metrics, and quality-latency-memory tradeoff report. Separate actual measurements/proofs, exploratory interpretation, and proposed work. State remaining uncertainty and the next scientific decision.

## Resources

- [Source reading guide](references/source-notes.md)
- [Task-local source excerpts](references/source-excerpts.json)
- [Scientific study record](templates/study-record.json)
