---
name: sa-qkd-model-key-routing
description: "Use when you need to design and test routing, scheduling, and buffer policies with correct key accounting."
---

# Model QKD routing and key lifecycles

## Inputs and scope

Network graph, trust domains, key supply, authenticated delivery, demands, and policy. Read [the QKD scientific contract](references/qkd-scientific-contract.md) and [shared research contract](references/research-contract.md). Recover prior choices and infer routine defaults; ask only for indispensable missing intent, access, or authorization.

Select the documented operations and supplied mathematical foundations needed for this task. Complete the supported subproblem before extending the study.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Define security domains, trusted relays, admissible paths, consumption per hop, and compromise assumptions.
2. Write conservation laws for generated, buffered, reserved, delivered, expired, wasted, and consumed key bits.
3. Test tiny path/ring cases including depletion, duplicate requests, failures, retries, and restart.
4. Compare policies at equal supply, application demand, key length/security, and classical overhead.
5. Use ablations to determine whether gains arise from scheduling, additional trust/resources, or hidden key reuse; confirm on new demand traces.

## Checks and failure handling

- A key identifier must not enable unintended reuse of one-time material.
- Alternative multipath policies require a stated adversary/combining model before secrecy claims.
- Preserve counterexamples, failed invariants, aborts, and inconclusive outcomes. Diagnose a minimal case within the retry budget before making downstream claims.

## Deliverable

Routing policy, trust and lifecycle map, conservation witnesses, and resource-matched comparison. Separate observations/proofs, interpretation, proposed work, and unresolved assumptions. Record the next scientific decision.

## Resources

- [Task-local exact source excerpts](references/source-excerpts.json)
- [Source reading guide](references/source-notes.md)
- [Scientific study record](templates/study-record.json)
