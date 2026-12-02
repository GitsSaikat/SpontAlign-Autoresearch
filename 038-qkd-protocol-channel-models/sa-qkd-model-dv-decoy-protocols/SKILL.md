---
name: sa-qkd-model-dv-decoy-protocols
description: "Use when you need to construct a discrete-variable QKD model with valid decoy and detection assumptions."
---

# Model DV and decoy-state protocols

## Inputs and scope

BB84/BBM92 or related protocol, intensities, bases, channel loss, and detector model. Read [the QKD scientific contract](references/qkd-scientific-contract.md) and [shared research contract](references/research-contract.md). Recover prior choices and infer routine defaults; ask only for indispensable missing intent, access, or authorization.

Select the documented operations and supplied mathematical foundations needed for this task. Complete the supported subproblem before extending the study.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Define preparation states, phase randomization, basis probabilities, signal/decoy labels, yields, and errors.
2. Verify detection probabilities and normalization in noiseless, high-loss, dark-count, and zero-intensity limits.
3. For weak coherent pulses, connect photon-number assumptions to decoy constraints and quantify truncation/tail treatment.
4. Compare configurations under identical emitted-pulse and security conventions; use TNO only within the supported proof/model.
5. Freeze candidate parameters and assess fresh counts or a separately certified finite-key calculation.

## Checks and failure handling

- Decoy yields are shared only under the required indistinguishability and source assumptions.
- A single-photon idealization does not certify a weak-coherent-pulse device.
- Preserve counterexamples, failed invariants, aborts, and inconclusive outcomes. Diagnose a minimal case within the retry budget before making downstream claims.

## Deliverable

Protocol/channel specification, limiting-case checks, decoy constraints, and scoped rate comparison. Separate observations/proofs, interpretation, proposed work, and unresolved assumptions. Record the next scientific decision.

## Resources

- [Task-local exact source excerpts](references/source-excerpts.json)
- [Source reading guide](references/source-notes.md)
- [Scientific study record](templates/study-record.json)
