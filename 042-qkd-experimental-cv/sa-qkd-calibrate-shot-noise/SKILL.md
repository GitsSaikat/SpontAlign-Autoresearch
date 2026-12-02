---
name: sa-qkd-calibrate-shot-noise
description: "Use when you need to validate CV-QKD normalization and quantify calibration uncertainty."
---

# Calibrate shot noise and excess noise

## Inputs and scope

Raw synthetic/authorized traces, vacuum/electronic references, gain settings, and estimator convention. Read [the QKD scientific contract](references/qkd-scientific-contract.md) and [shared research contract](references/research-contract.md). Recover prior choices and infer routine defaults; ask only for indispensable missing intent, access, or authorization.

Select the documented operations and supplied mathematical foundations needed for this task. Complete the supported subproblem before extending the study.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Separate electronic noise, shot noise, modulation variance, transmittance, and excess noise in declared units.
2. Check measurement conditions, linearity, saturation, LO/pilot power dependence, timing, and drift.
3. Estimate calibration uncertainty from independent blocks and propagate it through trusted/untrusted noise classification.
4. Use a synthetic unit conversion and a deliberately perturbed calibration as counterexamples to favorable bias.
5. Freeze the convention and repeat on fresh periods; withhold security-rate claims when the noise bound is not supported.

## Checks and failure handling

- Trusted-noise subtraction requires proof-compatible assumptions and calibrated uncertainty.
- Training or selecting calibration on the evaluated block can bias excess-noise estimates.
- Preserve counterexamples, failed invariants, aborts, and inconclusive outcomes. Diagnose a minimal case within the retry budget before making downstream claims.

## Deliverable

Calibration record, uncertainty budget, perturbation evidence, and valid normalized statistics. Separate observations/proofs, interpretation, proposed work, and unresolved assumptions. Record the next scientific decision.

## Resources

- [Task-local exact source excerpts](references/source-excerpts.json)
- [Source reading guide](references/source-notes.md)
- [Scientific study record](templates/study-record.json)
