---
name: sa-qec-analyze-finite-size-scaling
description: "Use when you need to check how conclusions depend on code size, rounds, rate, and finite-size corrections."
---

# Analyze finite-size QEC scaling

## Inputs and scope

Multiple sizes/rates/rounds, code parameters, raw counts, candidate scaling forms, and independent runs. Read [the QEC scientific contract](references/qec-scientific-contract.md) and [shared research contract](references/research-contract.md). Recover existing choices and infer ordinary defaults; ask only for indispensable scientific intent, access, or consequential authorization.

Select the documented operations and supplied mathematical foundations needed for this task. Complete the supported subproblem before extending the study.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. State the asymptotic claim and which finite-size observables could support or challenge it.
2. Preserve count-level likelihoods and distinguish parameter estimates from extrapolation.
3. Fit prespecified plausible forms with correction terms only when identifiable and inspect residuals.
4. Test stability to removing smallest sizes, changing justified windows, and alternate time scalings.
5. Report competing fits and predictive checks on held-out sizes instead of a single attractive collapse.

## Checks and failure handling

- A visually clean data collapse alone does not validate a universality claim.
- Do not fit many flexible forms and report only the one with a favorable asymptote.
- Preserve failed invariants and counterexamples. Diagnose the smallest suspect case within the retry budget; do not use invalid or missing outputs to support a claim.

## Deliverable

Scaling assumptions, fit diagnostics, sensitivity/predictive checks, and extrapolation limits. Separate actual measurements/proofs, exploratory interpretation, and proposed work. State remaining uncertainty and the next scientific decision.

## Resources

- [Source reading guide](references/source-notes.md)
- [Task-local source excerpts](references/source-excerpts.json)
- [Scientific study record](templates/study-record.json)
