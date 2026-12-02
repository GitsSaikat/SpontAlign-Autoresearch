---
name: sa-qec-construct-css-ldpc
description: "Use when you need to build a CSS or sparse quantum code candidate and assess its actual structural properties."
---

# Construct and audit CSS or quantum LDPC codes

## Inputs and scope

Construction or seed matrices, size constraints, desired rate/locality, and comparison family. Read [the QEC scientific contract](references/qec-scientific-contract.md) and [shared research contract](references/research-contract.md). Recover existing choices and infer ordinary defaults; ask only for indispensable scientific intent, access, or consequential authorization.

Select the documented operations and supplied mathematical foundations needed for this task. Complete the supported subproblem before extending the study.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Construct H_X and H_Z with explicit dimensions and verify H_X H_Z^T=0 over GF(2).
2. Compute k=n-rank(H_X)-rank(H_Z) and inspect redundant checks, isolated qubits, degrees, weights, and connected components.
3. Derive logical representatives and evaluate small-size distance exactly or report rigorous bounds/heuristics distinctly.
4. Compare candidates at matched task, noise, and resource assumptions rather than rate alone.
5. Preserve construction seeds, matrix hashes, rejected candidates, and the selection rule before confirmation.

## Checks and failure handling

- Sparse checks or growing k alone do not establish good asymptotic quantum LDPC parameters.
- Do not infer geometric locality or implementable syndrome circuits from a parity-check matrix.
- Preserve failed invariants and counterexamples. Diagnose the smallest suspect case within the retry budget; do not use invalid or missing outputs to support a claim.

## Deliverable

Construction generator, exact algebra audit, structural/distance evidence, and controlled comparison plan. Separate actual measurements/proofs, exploratory interpretation, and proposed work. State remaining uncertainty and the next scientific decision.

## Resources

- [Source reading guide](references/source-notes.md)
- [Task-local source excerpts](references/source-excerpts.json)
- [Scientific study record](templates/study-record.json)
