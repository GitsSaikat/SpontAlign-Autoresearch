---
name: sa-qkd-simulate-qkd-services
description: "Use when you need to evaluate QKD network service and key management using QKDNetSim."
---

# Simulate QKD services with ns-3

## Inputs and scope

ns-3/QKDNetSim build, key-supply model, topology, applications, API semantics, and traffic. Read [the QKD scientific contract](references/qkd-scientific-contract.md) and [shared research contract](references/research-contract.md). Recover prior choices and infer routine defaults; ask only for indispensable missing intent, access, or authorization.

Select the documented operations and supplied mathematical foundations needed for this task. Complete the supported subproblem before extending the study.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Verify build/version compatibility and a provided small example before altering topology.
2. Define how physical/secret key production enters key buffers; label fixed-rate supply as an assumed input.
3. Map ETSI key delivery, relay, buffers, encryption consumers, and classical packets to actual module behavior.
4. Audit generation, reservations, delivered/consumed/wasted keys, duplicate IDs, aborts, and depletion with tiny traces.
5. Compare service latency, blocking, availability, and net secret-key consumption at matched supply and security assumptions; preserve actual build/log evidence.

## Checks and failure handling

- Higher application throughput does not imply a higher QKD secret-key rate.
- Trusted-node relay changes end-to-end compromise assumptions; key mixing needs a separate security argument.
- Preserve counterexamples, failed invariants, aborts, and inconclusive outcomes. Diagnose a minimal case within the retry budget before making downstream claims.

## Deliverable

Build evidence or unexecuted recipe, key-flow model, conservation traces, and fair service comparison. Separate observations/proofs, interpretation, proposed work, and unresolved assumptions. Record the next scientific decision.

## Resources

- [Task-local exact source excerpts](references/source-excerpts.json)
- [Source reading guide](references/source-notes.md)
- [Scientific study record](templates/study-record.json)
