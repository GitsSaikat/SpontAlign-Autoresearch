---
name: sa-qec-lock-study-protocol
description: "Use when you need to specify a prospective QEC comparison with valid outcome and stopping definitions."
---

# Lock a QEC study protocol

## Inputs and scope

Question, code family/sizes, noise regimes, decoder variants, resource ceiling, and target claim. Read [the QEC scientific contract](references/qec-scientific-contract.md) and [shared research contract](references/research-contract.md). Recover existing choices and infer ordinary defaults; ask only for indispensable scientific intent, access, or consequential authorization.

Select the documented operations and supplied mathematical foundations needed for this task. Complete the supported subproblem before extending the study.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Define the estimand: logical failure per shot, round, operation, logical qubit, or a joint event, with explicit conversion assumptions.
2. Freeze code/circuit hashes, logical basis, syndrome conventions, rounds, boundaries, priors, decoder settings, and calibration/training access.
3. Separate pilot/tuning/confirmation tasks, seeds, and data; declare missing runs, discards, postselection, and adaptive sampling rules.
4. Budget failures/shots, simulation and decoding time, memory, tuning, and confirmation before execution.
5. Save a dated immutable protocol and append amendments with their effects on confirmatory status.

## Checks and failure handling

- Error-triggered stopping can require different inference from fixed-shot sampling.
- Do not compare aggregate success among accepted shots without reporting acceptance and unconditional cost.
- Preserve failed invariants and counterexamples. Diagnose the smallest suspect case within the retry budget; do not use invalid or missing outputs to support a claim.

## Deliverable

Protocol, independent-unit definition, sampling/stopping plan, budget, and amendment ledger. Separate actual measurements/proofs, exploratory interpretation, and proposed work. State remaining uncertainty and the next scientific decision.

## Resources

- [Source reading guide](references/source-notes.md)
- [Task-local source excerpts](references/source-excerpts.json)
- [Scientific study record](templates/study-record.json)
