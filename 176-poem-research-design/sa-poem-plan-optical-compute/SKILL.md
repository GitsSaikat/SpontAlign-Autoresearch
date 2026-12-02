---
name: sa-poem-plan-optical-compute
description: "Use when you need to plan optical compute and measurement budgets."
---

# Plan optical compute and measurement budgets

## Inputs and scope

Recover the scientific question, prior evidence, available models/data and resource budget. Infer routine defaults and record assumptions; ask only for indispensable intent, access or authorization. Read [the scientific contract](references/photonics-scientific-contract.md), [documented scope](references/documented-scope.md) and [execution contract](references/research-contract.md). State the physical decision this study could change.

## Workflow

1. Define the minimum precision and physical distinction the study must resolve.
2. Allocate separate budgets to resolution studies, candidate search, repeated measurements and independent confirmation.
3. Estimate memory, field-output volume, solver calls and instrument dwell time from a small representative task.
4. Bound optimizer evaluations and recovery retries; use reduced models only after checking the relevant observable.
5. Record actual resources and reallocate effort toward the uncertainty that most affects the scientific decision.

## Checks and failure handling

- Do not spend the confirmation budget tuning candidates or equate cheaper numerical settings with unchanged physics.
- Verify units, constitutive assumptions, reference normalization and a small known-answer case before scaling. Separate numerical, parameter, measurement and model-form uncertainty.
- Keep development and independent confirmation distinct. Bound candidates and resources; preserve adverse, null and inconclusive results and the exact checks performed.

## Deliverable

A falsifiable study plan or completed study record with explicit competing explanations and decision criteria. Save assumptions, source IDs, artifact identities, conventions, actual commands and outcomes, uncertainty, unresolved alternatives and one next discriminating action.

## Resources

- [Complete task source excerpts](references/source-excerpts.json)
- [Source-use record](references/source-use.json)
- [Documented definitions](references/documented-definitions.json)
- [Source attribution](references/source-attribution.json)
- [Scientific study record](templates/study-record.json)
- [Physical convention record](templates/optical-conventions.json)
