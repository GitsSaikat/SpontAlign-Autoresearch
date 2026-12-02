---
name: sa-qkd-specify-security-model
description: "Use when you need to define adversary capabilities and trusted components for a QKD investigation."
---

# Specify QKD security and trust

## Inputs and scope

Protocol, source and receiver architecture, classical communication, and claim target. Read [the QKD scientific contract](references/qkd-scientific-contract.md) and [shared research contract](references/research-contract.md). Recover prior choices and infer routine defaults; ask only for indispensable missing intent, access, or authorization.

Select the documented operations and supplied mathematical foundations needed for this task. Complete the supported subproblem before extending the study.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. State the ideal functionality and correctness/secrecy definition, including abort-conditioned quantities.
2. Inventory trusted devices, calibration, random sources, authenticated classical messages, and laboratory boundaries.
3. Specify collective/coherent attack scope and what Eve can access, including public announcements and side channels.
4. Link each assumption to a theorem, measured check, or unresolved obligation.
5. Design a perturbation or counterexample that exposes the effect of relaxing the most consequential assumption.

## Checks and failure handling

- QKD requires authenticated classical communication and a declared initial trust resource.
- A simulated attack demonstrates one failure mode; its absence does not prove security.
- Preserve counterexamples, failed invariants, aborts, and inconclusive outcomes. Diagnose a minimal case within the retry budget before making downstream claims.

## Deliverable

Threat/trust model, information-flow map, assumption tests, and allowed claim scope. Separate observations/proofs, interpretation, proposed work, and unresolved assumptions. Record the next scientific decision.

## Resources

- [Task-local exact source excerpts](references/source-excerpts.json)
- [Source reading guide](references/source-notes.md)
- [Scientific study record](templates/study-record.json)
