---
name: sa-qec-learn-decoders
description: "Use when you need to design a neural or learned decoder without oracle leakage or unfair baseline comparisons."
---

# Learn and validate QEC decoders

## Inputs and scope

Syndrome/data generator, code/observable conventions, allowed side information, training resources, and classical decoders. Read [the QEC scientific contract](references/qec-scientific-contract.md) and [shared research contract](references/research-contract.md). Recover existing choices and infer ordinary defaults; ask only for indispensable scientific intent, access, or consequential authorization.

Select the documented operations and supplied mathematical foundations needed for this task. Complete the supported subproblem before extending the study.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Define the output as a correction, logical frame, or intermediate score and verify its consistency with the code.
2. Split independent fault samples and any task/code/noise distributions according to the intended generalization claim.
3. Train only on permitted labels and calibration information; exclude latent fault locations from deployed inputs.
4. Compare with strong matching/BP-based controls under the same observations, noise knowledge, tuning, and timing boundaries.
5. Test held-out rates, sizes, rounds, drift, and failure modes as declared; charge training/inference hardware and preprocessing.

## Checks and failure handling

- Predicting exact physical faults is not the same objective as logical-class decoding.
- Preserve failed invariants and counterexamples. Diagnose the smallest suspect case within the retry budget; do not use invalid or missing outputs to support a claim.

## Deliverable

Data/access contract, learned-decoder specification, leakage audit, and fair generalization/resource evaluation. Separate actual measurements/proofs, exploratory interpretation, and proposed work. State remaining uncertainty and the next scientific decision.

## Resources

- [Source reading guide](references/source-notes.md)
- [Task-local source excerpts](references/source-excerpts.json)
- [Scientific study record](templates/study-record.json)
