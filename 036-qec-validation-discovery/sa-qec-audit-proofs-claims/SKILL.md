---
name: sa-qec-audit-proofs-claims
description: "Use when you need to check algebraic, distance, threshold, optimality, or fault-tolerance claims against their actual evidence."
---

# Audit QEC proofs and claim scope

## Inputs and scope

Claim/theorem source, assumptions, construction/decoder, proof or experiment, and relevant counterexamples. Read [the QEC scientific contract](references/qec-scientific-contract.md) and [shared research contract](references/research-contract.md). Recover existing choices and infer ordinary defaults; ask only for indispensable scientific intent, access, or consequential authorization.

Select the documented operations and supplied mathematical foundations needed for this task. Complete the supported subproblem before extending the study.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Identify quantifiers, noise/access assumptions, asymptotic regime, and whether the claim is algebraic or empirical.
2. Verify finite algebraic invariants and tractable cases independently while keeping numerical checks separate from proof.
3. Inspect where a derivation uses independence, locality, decoder optimality, or exhaustive-search completeness.
4. Seek counterexamples at changed boundaries, correlated noise, degeneracy, or finite-size regimes.
5. Rewrite the claim at the strongest directly supported scope and list unresolved proof obligations or required new studies.

## Checks and failure handling

- Syndrome satisfaction is not a proof of successful decoding or logical maximum likelihood.
- Simulation evidence alone cannot establish a theorem or asymptotic fault-tolerance threshold.
- Preserve failed invariants and counterexamples. Diagnose the smallest suspect case within the retry budget; do not use invalid or missing outputs to support a claim.

## Deliverable

Assumption/proof/evidence audit, counterexamples, and calibrated claim with outstanding obligations. Separate actual measurements/proofs, exploratory interpretation, and proposed work. State remaining uncertainty and the next scientific decision.

## Resources

- [Source reading guide](references/source-notes.md)
- [Task-local source excerpts](references/source-excerpts.json)
- [Scientific study record](templates/study-record.json)
