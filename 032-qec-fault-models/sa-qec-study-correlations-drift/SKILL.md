---
name: sa-qec-study-correlations-drift
description: "Use when you need to investigate decoder sensitivity to correlations, bias changes, leakage approximations, or calibration drift."
---

# Study correlated faults and drift

## Inputs and scope

Baseline fault model, altered physical mechanisms, calibration records, and decoder information policy. Read [the QEC scientific contract](references/qec-scientific-contract.md) and [shared research contract](references/research-contract.md). Recover existing choices and infer ordinary defaults; ask only for indispensable scientific intent, access, or consequential authorization.

Select the documented operations and supplied mathematical foundations needed for this task. Complete the supported subproblem before extending the study.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Define the correlation or drift mechanism independently of decoder output and keep physical parameters interpretable.
2. Build matched marginal controls to distinguish correlation effects from simply increasing error rates.
3. Test whether the simulator/DEM can represent the mechanism; document any surrogate rather than silently mapping it to independent Pauli noise.
4. Compare frozen, recalibrated, and adapted decoders using distinct calibration/evaluation data.
5. Examine failure clusters, logical channels, and robustness at equal total resources.

## Checks and failure handling

- A heralded erasure surrogate is not a complete leakage model.
- New calibration information must be charged and cannot use future held-out fault labels.
- Preserve failed invariants and counterexamples. Diagnose the smallest suspect case within the retry budget; do not use invalid or missing outputs to support a claim.

## Deliverable

Mechanism/control specification, representation limits, drift experiment, and scoped robustness findings. Separate actual measurements/proofs, exploratory interpretation, and proposed work. State remaining uncertainty and the next scientific decision.

## Resources

- [Source reading guide](references/source-notes.md)
- [Task-local source excerpts](references/source-excerpts.json)
- [Scientific study record](templates/study-record.json)
