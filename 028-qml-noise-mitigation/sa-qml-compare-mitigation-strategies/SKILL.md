---
name: sa-qml-compare-mitigation-strategies
description: "Use when you need to select and evaluate readout mitigation, CDR, twirling, or combined mitigation without selection leakage."
---

# Compare calibrated mitigation strategies

## Inputs and scope

Noise mechanism, executor, available calibration/training circuits, candidate strategies, and full resource budget. Read [the QML scientific contract](references/qml-scientific-contract.md) and [the shared research contract](references/research-contract.md). Recover established project choices; infer ordinary defaults within the contract. Ask only for indispensable missing scientific intent, access, or authorization.

Select the documented operations and supplied mathematical foundations needed for this task. Complete the supported subproblem before extending the study.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Match each strategy to the error it can address: assignment/readout errors, coherent errors, or learned correction of observable estimates.
2. Separate calibration and strategy-selection circuits from final target evaluations; record calibration ages and costs.
3. Validate readout matrix conventions/conditioning and CDR near-Clifford reference labels where used.
4. Test each component before combining techniques and retain raw results and corrected estimates separately.
5. Compare raw, component, and combined estimators at equal total measurement resources across relevant noise/drift conditions.

## Checks and failure handling

- Learned mitigation can overfit target circuits or leak ideal answers; preserve calibration/target separation.
- Clipping or probability projection changes bias and uncertainty and must be reported.
- If a check fails, preserve diagnostics, test the smallest suspected cause, and retry only within the declared budget. Keep invalid outputs out of claim support; record a precise blocker if unresolved.

## Deliverable

Strategy-selection protocol, calibration/target manifest, component ablations, and uncertainty/cost-aware assessment. Distinguish executed measurements, exploratory interpretations, and proposed next work.

## Resources

- [Source reading guide](references/source-notes.md)
- [Task-relevant source excerpts](references/source-excerpts.json)
- [Protocol and execution record](templates/study-record.json)
