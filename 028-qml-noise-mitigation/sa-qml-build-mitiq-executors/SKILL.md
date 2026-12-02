---
name: sa-qml-build-mitiq-executors
description: "Use when you need to connect circuit frameworks to Mitiq with correct result types and cost tracking."
---

# Build reliable Mitiq executors

## Inputs and scope

Supported circuit frontend, backend execution callable, observable, result type, shot policy, and retries. Read [the QML scientific contract](references/qml-scientific-contract.md) and [the shared research contract](references/research-contract.md). Recover established project choices; infer ordinary defaults within the contract. Ask only for indispensable missing scientific intent, access, or authorization.

Select the documented operations and supplied mathematical foundations needed for this task. Complete the supported subproblem before extending the study.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Inspect conversion support and define a callable that returns a float expectation, measurement result, or density matrix with the correct actual return annotation.
2. Verify single and batched calls preserve order and observable/wire semantics.
3. Run a known ideal circuit and a known noisy case before mitigation, preserving raw outcomes.
4. Track every backend execution, shot, calibration, duplicate-circuit reuse, and failure; make caching depend on circuit, parameters, noise, shots, and seed policy.
5. Exercise malformed results and partial failures, failing explicitly rather than converting errors into zero expectations.

## Checks and failure handling

- Mitiq uses return annotations to interpret executor outputs; an unannotated non-float can be misread.
- Reusing stochastic samples changes covariance and effective sample counts; record it and do not report cached calls as fresh shots.
- If a check fails, preserve diagnostics, test the smallest suspected cause, and retry only within the declared budget. Keep invalid outputs out of claim support; record a precise blocker if unresolved.

## Deliverable

Typed executor, conversion/observable tests, cost ledger, and verified raw-result contract. Distinguish executed measurements, exploratory interpretations, and proposed next work.

## Resources

- [Source reading guide](references/source-notes.md)
- [Task-relevant source excerpts](references/source-excerpts.json)
- [Protocol and execution record](templates/study-record.json)
