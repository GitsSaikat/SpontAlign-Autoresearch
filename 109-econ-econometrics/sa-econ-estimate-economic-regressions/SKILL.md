---
name: sa-econ-estimate-economic-regressions
description: "Use when you need to estimate economic associations with justified specifications."
---

# Estimate interpretable economic regressions

## Inputs and scope

Start from the economic question, available data/code, institutions and prior decisions. Infer routine defaults and record them. Ask only for indispensable intent, access or authorization. Read [the economics scientific contract](references/econ-scientific-contract.md) and [shared execution contract](references/research-contract.md). Define affected people and the decision that this study could change.

Read [the method decision card](references/method-decision-card.md) before choosing the design, estimand or computational method.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Specify outcome support, economic scale, target population and association or causal objective.
2. Choose OLS, GLM, count or quantile specifications from the observation process and target, including fixed effects only with a rationale.
3. Inspect rank, separation, missing-case exclusions, influential observations and fitted response behavior.
4. Choose covariance and degrees-of-freedom conventions from assignment and sampling dependence.
5. Report economically meaningful contrasts with uncertainty and compare a transparent baseline on the same sample.

## Checks and failure handling

- A logarithmic coefficient, elasticity and marginal effect need explicit scale conventions. Nonlinear-model coefficients are not average marginal effects.
- Run a tiny supported case before scale-up, preserve all failed and unfavorable outcomes, and diagnose discrepancies within a finite budget. Read the source coverage notes before inferring implementation support.
- Keep observations, causal assumptions, simulated predictions and normative welfare choices separately labeled. Examine subgroup losses and access burdens even when aggregate outcomes improve.

## Deliverable

A model record, diagnostic table and interpretable effect contrasts. Include actual execution and evidence status, artifact identities, distributional implications, unresolved alternatives and the next discriminating action.

## Resources

- [Exact task source excerpts](references/source-excerpts.json)
- [Task source reading guide](references/source-notes.md)
- [Economic study record](templates/study-record.json)
- [Policy options record](templates/policy-options.json)
