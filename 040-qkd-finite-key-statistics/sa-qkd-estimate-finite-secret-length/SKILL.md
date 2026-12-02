---
name: sa-qkd-estimate-finite-secret-length
description: "Use when you need to derive an accepted finite-block key length from an applicable entropy bound and public leakage."
---

# Estimate finite QKD secret length

## Inputs and scope

Primary finite-key theorem, validated counts, leakage, security parameters, and block/abort policy. Read [the QKD scientific contract](references/qkd-scientific-contract.md) and [shared research contract](references/research-contract.md). Recover prior choices and infer routine defaults; ask only for indispensable missing intent, access, or authorization.

Select the documented operations and supplied mathematical foundations needed for this task. Complete the supported subproblem before extending the study.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Map observed statistics to the theorem quantities without replacing phase error by bit error by fiat.
2. Obtain a conservative entropy bound with all statistical and source assumptions explicit.
3. Subtract reconciliation and verification leakage, privacy-amplification penalties, and other theorem terms exactly once.
4. Floor to integer length, enforce input-length/entropy constraints, and abort when the allowed length is nonpositive or obligations unresolved.
5. Report emitted pulses, accepted-block probability, net authentication consumption, and actual time alongside final length.

## Checks and failure handling

- Multiplying an asymptotic fraction by a finite block does not establish composable finite-key security.
- A generic hash or matching digest does not supply the missing entropy proof.
- Preserve counterexamples, failed invariants, aborts, and inconclusive outcomes. Diagnose a minimal case within the retry budget before making downstream claims.

## Deliverable

Term-by-term theorem-linked calculation, accepted length/abort result, and unconditional/net rate accounting. Separate observations/proofs, interpretation, proposed work, and unresolved assumptions. Record the next scientific decision.

## Resources

- [Task-local exact source excerpts](references/source-excerpts.json)
- [Source reading guide](references/source-notes.md)
- [Scientific study record](templates/study-record.json)
