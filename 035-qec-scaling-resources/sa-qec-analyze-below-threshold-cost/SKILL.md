---
name: sa-qec-analyze-below-threshold-cost
description: "Use when you need to estimate resource requirements for a target logical reliability without unsupported extrapolation."
---

# Analyze below-threshold overhead

## Inputs and scope

Code/decoder/noise family, measured below-threshold data, target operation/time reliability, and hardware assumptions. Read [the QEC scientific contract](references/qec-scientific-contract.md) and [shared research contract](references/research-contract.md). Recover existing choices and infer ordinary defaults; ask only for indispensable scientific intent, access, or consequential authorization.

Select the documented operations and supplied mathematical foundations needed for this task. Complete the supported subproblem before extending the study.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Define the target event, logical-qubit count, rounds/operation structure, and acceptable failure probability.
2. Estimate suppression versus distance using identifiable regimes and preserve uncertainty and model choice.
3. Translate to physical qubits, syndrome circuits, decoding memory/time, and ancillary resources under explicit layout assumptions.
4. Check sensitivity to physical rate, decoder degradation, correlated failures, and temporal dependence.
5. Report an achievable range or unresolved requirement and identify the next measurement that would constrain it.

## Checks and failure handling

- A memory experiment is not automatically a fault-tolerant computation overhead estimate.
- Do not convert block/round/joint failure rates using independence assumptions without stating and checking them.
- Preserve failed invariants and counterexamples. Diagnose the smallest suspect case within the retry budget; do not use invalid or missing outputs to support a claim.

## Deliverable

Reliability target, extrapolation model, resource ranges, sensitivities, and evidence gaps. Separate actual measurements/proofs, exploratory interpretation, and proposed work. State remaining uncertainty and the next scientific decision.

## Resources

- [Source reading guide](references/source-notes.md)
- [Task-local source excerpts](references/source-excerpts.json)
- [Scientific study record](templates/study-record.json)
