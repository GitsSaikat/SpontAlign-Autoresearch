---
name: sa-qha-model-process-variation
description: "Use when you need to predict process-sensitive device behavior and distinguish robustness from nominal optimization."
---

# Model fabrication variation

## Inputs and scope

Process distributions/correlations or explicit stress bounds, layout, and device evaluator. Read [the hardware scientific contract](references/qha-scientific-contract.md) and [shared research contract](references/research-contract.md). Recover prior choices and infer routine defaults; ask only for indispensable missing intent, access, or authorization.

Select the documented operations and supplied mathematical foundations needed for this task. Complete the supported subproblem before extending the study.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Map linewidth/gap, junction area/resistance, layer thickness, alignment, roughness and material variations to model parameters.
2. Separate measured process statistics from assumed distributions or adversarial stress intervals.
3. Include correlated and systematic wafer/chip variation and avoid independent-noise assumptions by default.
4. Compare nominal and perturbed observable distributions using a locked design/sample budget.
5. Validate against held-out process/device data when available and state where missing statistics prevent calibrated yield claims.

## Checks and failure handling

- A tolerance stress test is not a calibrated fabrication-yield estimate.
- Unconstrained perturbations can produce impossible geometries or invalid surrogate inputs.
- Preserve counterexamples, failed solves and inconclusive results. Diagnose a minimal case within the retry budget before downstream claims.

## Deliverable

Process-to-parameter model, correlated sensitivity, stress/yield scope, and validation needs. Separate observations/proofs, interpretation, proposed work and unresolved assumptions. Record the next scientific decision.

## Resources

- [Task-local exact source excerpts](references/source-excerpts.json)
- [Source reading guide](references/source-notes.md)
- [Scientific study record](templates/study-record.json)
