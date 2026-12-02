---
name: sa-cc-audit-encoding-size
description: "Use when you need to detect hidden instance expansion and pseudo-polynomial complexity claims."
---

# Audit encoding and input size

## Inputs and scope

Problem instances, encoding/decoding procedures, numeric parameters and claimed bound. Read [the complexity scientific contract](references/cc-scientific-contract.md) and [shared research contract](references/research-contract.md). Recover existing decisions; infer routine defaults and ask only for indispensable missing intent, access or authorization.

Select the documented operations and supplied mathematical foundations needed for this task. Complete the supported subproblem before extending the study.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Define valid encodings, decoding, equality and the input-size function.
2. Compute bit lengths for numeric magnitudes and distinguish unary, binary, sparse, dense and succinct representations.
3. Bound encoding and decoding costs and output sizes, including certificates.
4. Rewrite the claimed runtime in encoded input length and auxiliary parameters.
5. Construct an exponentially large numeric-value family with short encodings to challenge any polynomial-time assertion.

## Checks and failure handling

- A bound polynomial in a binary-encoded numeric value can be pseudo-polynomial.
- Correct decoding without an efficient decoder does not establish an efficient reduction.
- Preserve failed proofs, rejected conjectures, counterexamples and unknown outcomes. Diagnose within the recorded retry budget; do not silently weaken the statement.

## Deliverable

An encoding audit with size inequalities, costs and corrected complexity classification. Separate checked proofs, mathematical arguments, analyzer reports, empirical observations and proposed work. Record the assumptions and next scientific decision.

## Resources

- [Task-local exact source excerpts](references/source-excerpts.json)
- [Source reading guide](references/source-notes.md)
- [Scientific study record](templates/study-record.json)
