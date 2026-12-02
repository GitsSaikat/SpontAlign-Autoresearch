---
name: sa-qha-model-readout-measurement
description: "Use when you need to connect resonator or device dynamics to readout observables and backaction."
---

# Model readout and measurement

## Inputs and scope

Readout architecture, measurement operators/chain, calibration data or synthetic model, and decision rule. Read [the hardware scientific contract](references/qha-scientific-contract.md) and [shared research contract](references/research-contract.md). Recover prior choices and infer routine defaults; ask only for indispensable missing intent, access, or authorization.

Select the documented operations and supplied mathematical foundations needed for this task. Complete the supported subproblem before extending the study.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Define signals, noise, bandwidth, integration window, measurement efficiency and backaction model.
2. Separate state preparation, relaxation/leakage during measurement, assignment error and classifier performance.
3. Verify probability/POVM consistency and analytic measurement limits before fitting parameters.
4. Calibrate on designated data and compare frozen rules on fresh states/operating conditions with uncertainty.
5. Report readout fidelity, latency, demolition/backaction and resource tradeoffs under explicit definitions.

## Checks and failure handling

- A classifier score does not by itself quantify quantum measurement backaction.
- Thermal populations and preparation errors cannot be silently assigned to detector error.
- Preserve counterexamples, failed solves and inconclusive results. Diagnose a minimal case within the retry budget before downstream claims.

## Deliverable

Measurement model, calibration/held-out results, backaction limits and readout decision. Separate observations/proofs, interpretation, proposed work and unresolved assumptions. Record the next scientific decision.

## Resources

- [Task-local exact source excerpts](references/source-excerpts.json)
- [Source reading guide](references/source-notes.md)
- [Scientific study record](templates/study-record.json)
