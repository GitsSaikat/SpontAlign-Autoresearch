---
name: sa-qkd-validate-cv-dsp
description: "Use when you need to test synchronization, phase recovery, and DSP without evaluation leakage."
---

# Validate CV-QKD signal processing

## Inputs and scope

Synthetic/authorized receiver traces, pilot/reference signals, processing chain, and held-out blocks. Read [the QKD scientific contract](references/qkd-scientific-contract.md) and [shared research contract](references/research-contract.md). Recover prior choices and infer routine defaults; ask only for indispensable missing intent, access, or authorization.

Select the documented operations and supplied mathematical foundations needed for this task. Complete the supported subproblem before extending the study.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Define timing, frequency, filtering, phase recovery, resampling, and symbol-to-bit conventions.
2. Verify each stage on known synthetic signals and retain intermediate diagnostics within data permissions.
3. Keep secret symbol truth and test blocks out of fitted synchronization/denoising models unless the protocol allows disclosed training.
4. Ablate one processing decision at a time while preserving calibration and security conventions.
5. Measure held-out correlations, excess noise, frame acceptance, computational cost, and the effect on a separately justified key bound.

## Checks and failure handling

- Using true symbols to correct evaluation phases can create an oracle advantage.
- Better SNR after filtering may change effective sampling and security assumptions.
- Preserve counterexamples, failed invariants, aborts, and inconclusive outcomes. Diagnose a minimal case within the retry budget before making downstream claims.

## Deliverable

Replayable DSP recipe, known-answer tests, leakage audit, ablations, and held-out evidence. Separate observations/proofs, interpretation, proposed work, and unresolved assumptions. Record the next scientific decision.

## Resources

- [Task-local exact source excerpts](references/source-excerpts.json)
- [Source reading guide](references/source-notes.md)
- [Scientific study record](templates/study-record.json)
