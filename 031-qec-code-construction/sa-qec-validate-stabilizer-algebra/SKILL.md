---
name: sa-qec-validate-stabilizer-algebra
description: "Use when you need to verify binary symplectic representations, stabilizers, logical operators, and encoded dimension."
---

# Validate stabilizer code algebra

## Inputs and scope

Generator matrices or Pauli checks, phases where relevant, qubit order, and claimed code parameters. Read [the QEC scientific contract](references/qec-scientific-contract.md) and [shared research contract](references/research-contract.md). Recover existing choices and infer ordinary defaults; ask only for indispensable scientific intent, access, or consequential authorization.

Select the documented operations and supplied mathematical foundations needed for this task. Complete the supported subproblem before extending the study.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Declare the x/z column order, GF(2) arithmetic, and Pauli-phase convention.
2. Check symplectic commutation, independent stabilizer rank, and that the signed stabilizer group excludes minus identity.
3. For stabilizer codes verify k=n-rank(S); distinguish subsystem/gauge rank rules rather than reusing this formula blindly.
4. Check logical operators commute with stabilizers and have the required mutual anticommutation and independence modulo the stabilizer.
5. Verify syndromes and residual logical signatures on tiny exhaustive examples before downstream simulation.

## Checks and failure handling

- Floating-point rank is not GF(2) rank.
- A syndrome-zero Pauli can still be a nontrivial logical operator; distinguish normalizer membership from stabilizer membership.
- Preserve failed invariants and counterexamples. Diagnose the smallest suspect case within the retry budget; do not use invalid or missing outputs to support a claim.

## Deliverable

Code/convention manifest, exact rank/commutation checks, logical basis, and counterexamples for invalid claims. Separate actual measurements/proofs, exploratory interpretation, and proposed work. State remaining uncertainty and the next scientific decision.

## Resources

- [Source reading guide](references/source-notes.md)
- [Task-local source excerpts](references/source-excerpts.json)
- [Scientific study record](templates/study-record.json)
