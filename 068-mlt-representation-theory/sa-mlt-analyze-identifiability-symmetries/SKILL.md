---
name: sa-mlt-analyze-identifiability-symmetries
description: "Use when you need to determine which model properties are identifiable and how symmetries affect theorem statements."
---

# Analyze identifiability and symmetries

## Inputs and scope

Model map, observations, parameter equivalences and claimed uniqueness/recovery result. Read [the ML/AI theory scientific contract](references/mlt-scientific-contract.md) and [shared research contract](references/research-contract.md). Recover prior decisions and infer routine defaults; ask only for indispensable missing intent, access or authorization.

Select the documented operations and supplied mathematical foundations needed for this task. Complete the supported subproblem before extending the study.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Define the observational map and exact equivalence relation on parameters.
2. Exhibit transformations that preserve predictions, loss or distributions.
3. Distinguish parameter uniqueness, equivalence-class recovery and prediction uniqueness.
4. Derive local rank/curvature or global structural conditions and challenge them with explicit equivalent models.
5. Reformulate recovery and conditioning guarantees on the correct quotient or normalized domain.

## Checks and failure handling

- A singular Hessian may reflect symmetry rather than poor prediction behavior.
- Local identifiability does not establish global uniqueness.
- Preserve rejected conjectures, failed proofs, counterexamples and inconclusive runs. Diagnose within budget and record statement or assumption changes explicitly.

## Deliverable

A symmetry map, identifiable target and corrected recovery theorem or counterexample. Separate conjectures, mathematical arguments, symbolic/numerical results, exact certificates and kernel-checked statements. Record the assumptions and next scientific decision.

## Resources

- [Task-local exact source excerpts](references/source-excerpts.json)
- [Source reading guide](references/source-notes.md)
- [Scientific study record](templates/study-record.json)
