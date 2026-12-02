---
name: sa-qkd-design-privacy-amplification
description: "Use when you need to apply proof-compatible seeded privacy amplification to an established entropy bound."
---

# Design QKD privacy amplification

## Inputs and scope

Corrected block length, theorem-backed conditional smooth min-entropy, leakage, output length, and extractor definition. Read [the QKD scientific contract](references/qkd-scientific-contract.md) and [shared research contract](references/research-contract.md). Recover prior choices and infer routine defaults; ask only for indispensable missing intent, access, or authorization.

Select the documented operations and supplied mathematical foundations needed for this task. Complete the supported subproblem before extending the study.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Identify precisely what public transcript and Eve system condition the entropy bound.
2. Select a strong seeded extractor such as a justified two-universal Toeplitz family and apply the matching leftover-hash theorem/constants.
3. Require an independent seed with the prescribed distribution; its publicity is allowed by the theorem, not its dependence on secret input.
4. Check bit ordering, matrix/seed dimensions, integer length, zero/negative-length aborts, and known vectors independently.
5. Reevaluate each backend primitive, including TNO hashing semantics, before making an information-theoretic security claim; record metadata only for real keys.

## Checks and failure handling

- Ordinary digest truncation is not automatically the extractor family assumed by a QKD proof.
- Hashing an uncertain or exposed string cannot create entropy.
- Preserve counterexamples, failed invariants, aborts, and inconclusive outcomes. Diagnose a minimal case within the retry budget before making downstream claims.

## Deliverable

Extractor specification, independent arithmetic tests, theorem-linked length calculation, and implementation checks. Separate observations/proofs, interpretation, proposed work, and unresolved assumptions. Record the next scientific decision.

## Resources

- [Task-local exact source excerpts](references/source-excerpts.json)
- [Source reading guide](references/source-notes.md)
- [Scientific study record](templates/study-record.json)
