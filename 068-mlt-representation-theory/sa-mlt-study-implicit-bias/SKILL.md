---
name: sa-mlt-study-implicit-bias
description: "Use when you need to investigate which solution an optimization procedure selects beyond minimizing its objective."
---

# Study implicit bias and optimization limits

## Inputs and scope

Overparameterized model, loss, initialization, update and candidate limiting characterization. Read [the ML/AI theory scientific contract](references/mlt-scientific-contract.md) and [shared research contract](references/research-contract.md). Recover prior decisions and infer routine defaults; ask only for indispensable missing intent, access or authorization.

Select the documented operations and supplied mathematical foundations needed for this task. Complete the supported subproblem before extending the study.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Distinguish objective convergence, parameter convergence and directional convergence.
2. Derive invariants or reduced dynamics in a tractable model.
3. State dependence on initialization, step schedule, parametrization and separability.
4. Construct competing minimizers and challenge the candidate selection principle analytically and numerically.
5. Prove the restricted mechanism before transferring it to broader architectures; select the argument supported by the bundled definitions.

## Checks and failure handling

- Vanishing loss can coexist with diverging parameter norm.
- A special linear-model result does not automatically extend to nonlinear networks.
- Preserve rejected conjectures, failed proofs, counterexamples and inconclusive runs. Diagnose within budget and record statement or assumption changes explicitly.

## Deliverable

A scoped implicit-bias conjecture or theorem with dynamics and counterfamily evidence. Separate conjectures, mathematical arguments, symbolic/numerical results, exact certificates and kernel-checked statements. Record the assumptions and next scientific decision.

## Resources

- [Task-local exact source excerpts](references/source-excerpts.json)
- [Source reading guide](references/source-notes.md)
- [Scientific study record](templates/study-record.json)
