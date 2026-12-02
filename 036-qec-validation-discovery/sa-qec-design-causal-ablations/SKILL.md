---
name: sa-qec-design-causal-ablations
description: "Use when you need to test why a QEC construction, schedule, or decoder changes performance."
---

# Design explanatory QEC ablations

## Inputs and scope

Mechanistic hypothesis, baseline/variant, code/fault information, candidate interventions, and budget. Read [the QEC scientific contract](references/qec-scientific-contract.md) and [shared research contract](references/research-contract.md). Recover existing choices and infer ordinary defaults; ask only for indispensable scientific intent, access, or consequential authorization.

Select the documented operations and supplied mathematical foundations needed for this task. Complete the supported subproblem before extending the study.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Map the explanation to a controlled change and list simultaneous changes in distance, gate exposure, priors, and computational effort.
2. Add controls that match those confounders where feasible and name what remains unidentifiable.
3. Use common detector samples for decoder-only comparisons and freshly validated circuits for circuit changes.
4. Analyze logical failure classes and difficult instances, not only aggregate rates.
5. Confirm the proposed mechanism with a distinct intervention or fresh regime before upgrading the explanation to a supported claim.

## Checks and failure handling

- Ablations that alter the physical task cannot isolate decoder quality alone.
- Mark post hoc explanatory analyses exploratory and retain contradictory outcomes.
- Preserve failed invariants and counterexamples. Diagnose the smallest suspect case within the retry budget; do not use invalid or missing outputs to support a claim.

## Deliverable

Intervention/confound matrix, paired or matched results, failure-class evidence, and mechanism assessment. Separate actual measurements/proofs, exploratory interpretation, and proposed work. State remaining uncertainty and the next scientific decision.

## Resources

- [Source reading guide](references/source-notes.md)
- [Task-local source excerpts](references/source-excerpts.json)
- [Scientific study record](templates/study-record.json)
