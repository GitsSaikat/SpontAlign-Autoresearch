---
name: sa-qec-analyze-fault-propagation
description: "Use when you need to test whether an extraction schedule or logical gadget handles its declared fault set."
---

# Analyze fault propagation and fault tolerance

## Inputs and scope

Circuit/gadget, stabilizer/logical specification, input/output contract, fault locations, and tolerated order. Read [the QEC scientific contract](references/qec-scientific-contract.md) and [shared research contract](references/research-contract.md). Recover existing choices and infer ordinary defaults; ask only for indispensable scientific intent, access, or consequential authorization.

Select the documented operations and supplied mathematical foundations needed for this task. Complete the supported subproblem before extending the study.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Define the precise fault-tolerance property and distinguish memory preservation, detection, correction, and logical-operation correctness.
2. Propagate small Pauli faults through Clifford operations or use an appropriate independent reference for non-Clifford behavior.
3. Enumerate low-order faults within budget and inspect hook errors, correlated data damage, boundary cases, and malformed outcomes.
4. Identify explicit counterexample faults and test proposed schedule/verification changes.
5. Report complete enumeration, partial coverage, and theorem assumptions separately before extrapolating to larger sizes.

## Checks and failure handling

- Passing single-fault checks is not proof for arbitrary fault weight.
- Stim stabilizer simulation does not directly validate general non-Clifford or leakage dynamics.
- Preserve failed invariants and counterexamples. Diagnose the smallest suspect case within the retry budget; do not use invalid or missing outputs to support a claim.

## Deliverable

Fault-tolerance statement, propagation/enumeration record, failure witnesses, and scoped conclusions. Separate actual measurements/proofs, exploratory interpretation, and proposed work. State remaining uncertainty and the next scientific decision.

## Resources

- [Source reading guide](references/source-notes.md)
- [Task-local source excerpts](references/source-excerpts.json)
- [Scientific study record](templates/study-record.json)
