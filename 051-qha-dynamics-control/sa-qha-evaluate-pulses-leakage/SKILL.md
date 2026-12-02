---
name: sa-qha-evaluate-pulses-leakage
description: "Use when you need to assess hardware control beyond an ideal two-level target."
---

# Evaluate control pulses and leakage

## Inputs and scope

Device Hamiltonian, drive transfer model, waveform constraints, noise, and gate/operation target. Read [the hardware scientific contract](references/qha-scientific-contract.md) and [shared research contract](references/research-contract.md). Recover prior choices and infer routine defaults; ask only for indispensable missing intent, access, or authorization.

Select the documented operations and supplied mathematical foundations needed for this task. Complete the supported subproblem before extending the study.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Define lab/rotating frames, amplitude/bandwidth limits, target phase, computational subspace and fidelity metric.
2. Validate analytic small limits and pulse-frame/unit transformations before optimization.
3. Simulate relevant higher states and physical transfer functions, including leakage and coherent phase errors.
4. Compare pulses at matched duration/power/calibration/noise and separate conditional-subspace metrics from total performance.
5. Freeze a candidate and confirm across detuning, process/noise variations and finer numerical settings.

## Checks and failure handling

- Renormalizing a leaked state can conceal low unconditional success.
- Optimizing against an idealized drive cannot validate a real instrument transfer chain.
- Preserve counterexamples, failed solves and inconclusive results. Diagnose a minimal case within the retry budget before downstream claims.

## Deliverable

Pulse/model specification, leakage/resource metrics, numerical checks and robust comparison. Separate observations/proofs, interpretation, proposed work and unresolved assumptions. Record the next scientific decision.

## Resources

- [Task-local exact source excerpts](references/source-excerpts.json)
- [Source reading guide](references/source-notes.md)
- [Scientific study record](templates/study-record.json)
