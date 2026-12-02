---
name: sa-qkd-audit-device-imperfections
description: "Use when you need to test how source and detector imperfections change QKD conclusions."
---

# Audit QKD device imperfections

## Inputs and scope

Device model or authorized calibration data and a proposed security/performance claim. Read [the QKD scientific contract](references/qkd-scientific-contract.md) and [shared research contract](references/research-contract.md). Recover prior choices and infer routine defaults; ask only for indispensable missing intent, access, or authorization.

Select the documented operations and supplied mathematical foundations needed for this task. Complete the supported subproblem before extending the study.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. List phase/intensity fluctuations, detector efficiency mismatch, dead time, afterpulsing, timing, and basis-dependent preparation as applicable.
2. Classify each effect as measured, modeled, trusted, untrusted, or omitted.
3. Construct a bounded synthetic perturbation that could invalidate the favored explanation.
4. Propagate uncertainty into observables and proof-compatible parameters rather than only subtracting a best-fit noise estimate.
5. Decide whether the original theorem still applies, a stronger model is required, or the claim must remain provisional.

## Checks and failure handling

- A simulator component may omit an experimentally relevant leakage channel.
- Better agreement with calibration data does not by itself establish adversarial security.
- Preserve counterexamples, failed invariants, aborts, and inconclusive outcomes. Diagnose a minimal case within the retry budget before making downstream claims.

## Deliverable

Imperfection ledger, sensitivity/counterexample study, and revised proof applicability. Separate observations/proofs, interpretation, proposed work, and unresolved assumptions. Record the next scientific decision.

## Resources

- [Task-local exact source excerpts](references/source-excerpts.json)
- [Source reading guide](references/source-notes.md)
- [Scientific study record](templates/study-record.json)
