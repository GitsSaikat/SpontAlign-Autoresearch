---
name: sa-qec-lead-discovery
description: "Use when you need to carry a broad quantum error correction question through an autonomous bounded scientific cycle."
---

# Lead QEC discovery

## Inputs and scope

Scientific aim, existing project/evidence, available tools and compute; infer ordinary implementation choices. Read [the QEC scientific contract](references/qec-scientific-contract.md) and [shared research contract](references/research-contract.md). Recover existing choices and infer ordinary defaults; ask only for indispensable scientific intent, access, or consequential authorization.

Select the documented operations and supplied mathematical foundations needed for this task. Complete the supported subproblem before extending the study.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Recover actual state and outputs. Define whether the target is a code property, decoder, memory experiment, fault-tolerant operation, or resource tradeoff.
2. Form competing explanations, including a representation bug, mismatched information, and finite-sampling effects; state predictions that distinguish them.
3. Choose the smallest informative comparison and lock code, noise model, extraction schedule, decoder information, metric units, independent units, and resources before execution.
4. Route by public skill names to algebra, fault models, decoding, simulation, scaling, and validation. Prove small invariants or exhaustively test tiny examples before Monte Carlo.
5. Run a bounded pilot, retain all failures and null results, and inspect residual errors and logical classes rather than chasing a favorable rate.
6. Update explanations, return to literature for surprising effects, and choose fresh confirmation, a new discriminating study, or a justified stop. Save an executable handoff.

## Checks and failure handling

- Correct syndrome matching does not establish logical success.
- No observed failures is an upper bound problem, not evidence of zero error.
- Autonomous discovery is an evidence-led workflow goal, not a guarantee; stop when the question is answered or resources expire.
- Preserve failed invariants and counterexamples. Diagnose the smallest suspect case within the retry budget; do not use invalid or missing outputs to support a claim.

## Deliverable

Locked study, competing-hypothesis ledger, verified code/decoder contracts, actual results, resource ledger, scoped findings, and next decision. Separate actual measurements/proofs, exploratory interpretation, and proposed work. State remaining uncertainty and the next scientific decision.

## Resources

- [Source reading guide](references/source-notes.md)
- [Task-local source excerpts](references/source-excerpts.json)
- [Scientific study record](templates/study-record.json)

- [Exact tiny-code reference and fixed-shot bounds](scripts/qec_reference.py)
- [Optional library API smoke checks](scripts/check_qec_backends.py)
- [Bounded surface-memory pilot](scripts/run_memory_pilot.py)
