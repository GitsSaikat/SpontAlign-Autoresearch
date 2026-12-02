---
name: sa-qha-infer-calibrated-device-models
description: "Use when you need to fit device parameters while accounting for uncertainty and model discrepancy."
---

# Infer calibrated device models

## Inputs and scope

Authorized/synthetic measurements, measurement model, parameter priors/bounds, and scientific target. Read [the hardware scientific contract](references/qha-scientific-contract.md) and [shared research contract](references/research-contract.md). Recover prior choices and infer routine defaults; ask only for indispensable missing intent, access, or authorization.

Select the documented operations and supplied mathematical foundations needed for this task. Complete the supported subproblem before extending the study.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Audit provenance, units, repeated/independent measurements and preprocessing.
2. Identify observables that distinguish physical parameters from calibration offsets and model discrepancy.
3. Fit competing models with uncertainty and diagnose residual structure and alternative parameter solutions.
4. Evaluate predictive calibration on held-out settings rather than only training fit.
5. Propagate uncertainty to a concrete design decision and choose the next informative measurement if the decision remains unresolved.

## Checks and failure handling

- A precise fit conditional on an incorrect model can still be physically wrong.
- Reusing evaluation data for calibration requires a revised evidence claim.
- Preserve counterexamples, failed solves and inconclusive results. Diagnose a minimal case within the retry budget before downstream claims.

## Deliverable

Calibrated model/alternatives, identifiability, held-out prediction and decision uncertainty. Separate observations/proofs, interpretation, proposed work and unresolved assumptions. Record the next scientific decision.

## Resources

- [Task-local exact source excerpts](references/source-excerpts.json)
- [Source reading guide](references/source-notes.md)
- [Scientific study record](templates/study-record.json)
