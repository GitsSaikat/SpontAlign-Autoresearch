---
name: sa-qkd-account-authentication-keys
description: "Use when you need to model authenticated classical communication and net secret-key consumption."
---

# Account for QKD authentication and keys

## Inputs and scope

Authentication construction, preshared resources or other trust mechanism, session schedule, and key management. Read [the QKD scientific contract](references/qkd-scientific-contract.md) and [shared research contract](references/research-contract.md). Recover prior choices and infer routine defaults; ask only for indispensable missing intent, access, or authorization.

Select the documented operations and supplied mathematical foundations needed for this task. Complete the supported subproblem before extending the study.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Specify which messages are authenticated and the adversarial modification/replay model.
2. Map tag/seed/pad requirements and failure bounds to the chosen construction; justify any reuse or recycling.
3. Count initial consumption, per-session authentication, verification, aborts, application delivery, and reserved future authentication keys.
4. Test state transitions using synthetic identifiers, especially aborts, duplicate requests, exhaustion, and restart.
5. Report gross generation and net delivered usable key with the trust and compromise assumptions for every relay.

## Checks and failure handling

- A QKD channel cannot establish unauthenticated identities by itself.
- PQC-authenticated initialization has a different initial security assumption from preshared information-theoretic authentication.
- Preserve counterexamples, failed invariants, aborts, and inconclusive outcomes. Diagnose a minimal case within the retry budget before making downstream claims.

## Deliverable

Authentication protocol, key lifecycle/conservation audit, net-yield budget, and trust statement. Separate observations/proofs, interpretation, proposed work, and unresolved assumptions. Record the next scientific decision.

## Resources

- [Task-local exact source excerpts](references/source-excerpts.json)
- [Source reading guide](references/source-notes.md)
- [Scientific study record](templates/study-record.json)
