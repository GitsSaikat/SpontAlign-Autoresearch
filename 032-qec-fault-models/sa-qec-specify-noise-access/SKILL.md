---
name: sa-qec-specify-noise-access
description: "Use when you need to define physically interpretable fault models and fair information access for QEC studies."
---

# Specify QEC noise and decoder information

## Inputs and scope

Physical mechanism or synthetic assumptions, code/circuit operations, units, correlations, and decoder access. Read [the QEC scientific contract](references/qec-scientific-contract.md) and [shared research contract](references/research-contract.md). Recover existing choices and infer ordinary defaults; ask only for indispensable scientific intent, access, or consequential authorization.

Select the documented operations and supplied mathematical foundations needed for this task. Complete the supported subproblem before extending the study.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Distinguish code-capacity, phenomenological, and circuit-level noise and specify each preparation, idle, gate, reset, and measurement channel.
2. Record bias, correlations, leakage/heralding, time dependence, and supported approximations explicitly.
3. Define which priors/calibrations and side information each decoder receives, excluding hidden fault labels and future data when inappropriate.
4. Validate elementary fault distributions and probabilities with small exact checks.
5. Separate model-matched, mismatched, and out-of-distribution evaluations before collecting results.

## Checks and failure handling

- A Pauli-twirled or independent model need not preserve coherent/correlated device effects.
- Never compare decoders with different privileged information without labeling that difference.
- Preserve failed invariants and counterexamples. Diagnose the smallest suspect case within the retry budget; do not use invalid or missing outputs to support a claim.

## Deliverable

Noise/access contract, elementary validation, approximation limits, and evaluation regimes. Separate actual measurements/proofs, exploratory interpretation, and proposed work. State remaining uncertainty and the next scientific decision.

## Resources

- [Source reading guide](references/source-notes.md)
- [Task-local source excerpts](references/source-excerpts.json)
- [Scientific study record](templates/study-record.json)
