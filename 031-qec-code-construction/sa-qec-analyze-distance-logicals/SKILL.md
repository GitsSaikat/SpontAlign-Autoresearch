---
name: sa-qec-analyze-distance-logicals
description: "Use when you need to determine exact or bounded code/circuit distance and classify harmful residual operators."
---

# Analyze distance and logical failure classes

## Inputs and scope

Code generators/logicals or detector model, allowed fault set and weights, system size, and search budget. Read [the QEC scientific contract](references/qec-scientific-contract.md) and [shared research contract](references/research-contract.md). Recover existing choices and infer ordinary defaults; ask only for indispensable scientific intent, access, or consequential authorization.

Select the documented operations and supplied mathematical foundations needed for this task. Complete the supported subproblem before extending the study.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. State whether distance counts physical Pauli weight, circuit faults, detector-graph edges, or a biased weighted cost.
2. Exhaustively enumerate tiny cases and test normalizer membership modulo the stabilizer, or fault effects modulo detectors/logicals.
3. For larger cases use justified bounds/search algorithms and record termination and optimality status.
4. Separate undetected errors, detected-but-misdecoded logicals, and harmless stabilizer residuals.
5. Use discovered low-weight counterexamples to challenge construction/schedule claims and propose targeted fixes.

## Checks and failure handling

- A shortest graphlike error search need not find the minimum arbitrary hypergraph fault.
- A found weight gives an upper bound unless completeness/optimality establishes equality.
- Preserve failed invariants and counterexamples. Diagnose the smallest suspect case within the retry budget; do not use invalid or missing outputs to support a claim.

## Deliverable

Distance definition, exact/bounded result, search evidence, and explicit logical-fault witnesses. Separate actual measurements/proofs, exploratory interpretation, and proposed work. State remaining uncertainty and the next scientific decision.

## Resources

- [Source reading guide](references/source-notes.md)
- [Task-local source excerpts](references/source-excerpts.json)
- [Scientific study record](templates/study-record.json)
