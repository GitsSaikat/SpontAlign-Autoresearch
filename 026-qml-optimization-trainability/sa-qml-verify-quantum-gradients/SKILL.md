---
name: sa-qml-verify-quantum-gradients
description: "Use when you need to select and validate analytic, adjoint, backpropagation, parameter-shift, or stochastic gradients."
---

# Verify quantum gradients

## Inputs and scope

Circuit gates and parameter occurrences, objective/readout, backend, shot mode, interface, and precision. Read [the QML scientific contract](references/qml-scientific-contract.md) and [the shared research contract](references/research-contract.md). Recover established project choices; infer ordinary defaults within the contract. Ask only for indispensable missing scientific intent, access, or authorization.

Select the documented operations and supplied mathematical foundations needed for this task. Complete the supported subproblem before extending the study.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Identify each parameter generator and the supported gradient method for its gate, measurement, and device.
2. Test a small circuit against central differences and, when available, an independent analytic formula.
3. For shifted gate expectations apply the correct chain rule through the loss; handle shared parameters and nonstandard generators explicitly.
4. Compare finite-shot estimates over repeated independent seeds and quantify estimator variance and total calls.
5. Freeze a verified gradient path before comparing optimizers or scaling depth.

## Checks and failure handling

- The simple plus/minus pi-over-two rule applies only under its generator assumptions.
- Shifting an entire nonlinear loss is generally not equivalent to differentiating it through shifted expectations.
- If a check fails, preserve diagnostics, test the smallest suspected cause, and retry only within the declared budget. Keep invalid outputs out of claim support; record a precise blocker if unresolved.

## Deliverable

Gradient-method rationale, numerical/stochastic checks, tolerances, and evaluation-cost ledger. Distinguish executed measurements, exploratory interpretations, and proposed next work.

## Resources

- [Source reading guide](references/source-notes.md)
- [Task-relevant source excerpts](references/source-excerpts.json)
- [Protocol and execution record](templates/study-record.json)
