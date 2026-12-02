---
name: sa-qha-estimate-robust-yield
description: "Use when you need to quantify design robustness or yield under justified process and operating uncertainty."
---

# Estimate robust device yield

## Inputs and scope

Frozen design, tolerance/distribution model, acceptance criteria and statistical budget. Read [the hardware scientific contract](references/qha-scientific-contract.md) and [shared research contract](references/research-contract.md). Recover prior choices and infer routine defaults; ask only for indispensable missing intent, access, or authorization.

Select the documented operations and supplied mathematical foundations needed for this task. Complete the supported subproblem before extending the study.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Separate epistemic model uncertainty, numerical error and aleatoric process variation.
2. Define correlated/systematic variation, sample/independent unit and a physically valid parameter domain.
3. Lock pass/fail criteria and evaluate all trials, including failed solves as separately reported outcomes.
4. Estimate yield only under the stated distribution with appropriate uncertainty; report stress bounds separately.
5. Validate distributions and predictions against fresh fabrication/calibration evidence before generalizing beyond the model.

## Checks and failure handling

- Zero failures in a finite sample does not imply perfect fabrication yield.
- Assuming independent Gaussian variation without data does not produce a calibrated manufacturing forecast.
- Preserve counterexamples, failed solves and inconclusive results. Diagnose a minimal case within the retry budget before downstream claims.

## Deliverable

Uncertainty model, all outcomes, yield-or-stress evidence and process-validation limits. Separate observations/proofs, interpretation, proposed work and unresolved assumptions. Record the next scientific decision.

## Resources

- [Task-local exact source excerpts](references/source-excerpts.json)
- [Source reading guide](references/source-notes.md)
- [Scientific study record](templates/study-record.json)
