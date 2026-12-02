---
name: sa-qkd-simulate-physical-networks
description: "Use when you need to study QKD physical/protocol timing with SeQUeNCe under explicit abstractions."
---

# Simulate QKD network physics

## Inputs and scope

Topology, protocol, loss/detector/time model, simulator version, and question. Read [the QKD scientific contract](references/qkd-scientific-contract.md) and [shared research contract](references/research-contract.md). Recover prior choices and infer routine defaults; ask only for indispensable missing intent, access, or authorization.

Select the documented operations and supplied mathematical foundations needed for this task. Complete the supported subproblem before extending the study.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Map nodes, channels, sources, detectors, classical delay, and protocol state to supported SeQUeNCe components.
2. Validate single-link/noiseless/loss limits and event ordering before a network sweep.
3. Distinguish sifted or postprocessed keys from a proof-derived finite secret-key supply; document any abstract security assumption.
4. Freeze topology, loads, seeds, timing resolution, and replication/independent units; run a bounded pilot.
5. Explain bottlenecks with controlled changes and confirm on fresh seeds/topologies rather than a single favorable trace.

## Checks and failure handling

- Quantum-network simulation does not certify optical hardware or end-to-end secrecy.
- Simulator time units must be converted explicitly before reporting bits per second.
- Preserve counterexamples, failed invariants, aborts, and inconclusive outcomes. Diagnose a minimal case within the retry budget before making downstream claims.

## Deliverable

Versioned network model, event/conservation checks, replicated evidence, and physical/security limits. Separate observations/proofs, interpretation, proposed work, and unresolved assumptions. Record the next scientific decision.

## Resources

- [Task-local exact source excerpts](references/source-excerpts.json)
- [Source reading guide](references/source-notes.md)
- [Scientific study record](templates/study-record.json)
