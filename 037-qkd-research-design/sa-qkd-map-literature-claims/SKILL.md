---
name: sa-qkd-map-literature-claims
description: "Use when you need to identify informative QKD research gaps without conflating incompatible security results."
---

# Map QKD literature and assumptions

## Inputs and scope

Scientific question and candidate protocols or publications. Read [the QKD scientific contract](references/qkd-scientific-contract.md) and [shared research contract](references/research-contract.md). Recover prior choices and infer routine defaults; ask only for indispensable missing intent, access, or authorization.

Select the documented operations and supplied mathematical foundations needed for this task. Complete the supported subproblem before extending the study.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Retrieve original papers, security definitions, code, and errata rather than relying on a rate plot alone.
2. Extract attack classes, source/detector trust, dimensional assumptions, finite/asymptotic regime, authentication, and normalization.
3. Reconcile assumptions before comparing distances, rates, or security parameters.
4. Search for existing mechanisms and counterexamples to the proposed novelty claim; record unresolved coverage.
5. Select a falsifiable gap and specify evidence needed to advance beyond existing results.

## Checks and failure handling

- Calling a result composable, MDI, or device independent requires the matching theorem and implementation assumptions.
- Missing literature coverage is uncertainty, not evidence of novelty.
- Preserve counterexamples, failed invariants, aborts, and inconclusive outcomes. Diagnose a minimal case within the retry budget before making downstream claims.

## Deliverable

Assumption-aligned evidence table, verified references, research gap, and novelty validated scope. Separate observations/proofs, interpretation, proposed work, and unresolved assumptions. Record the next scientific decision.

## Resources

- [Task-local exact source excerpts](references/source-excerpts.json)
- [Source reading guide](references/source-notes.md)
- [Scientific study record](templates/study-record.json)
