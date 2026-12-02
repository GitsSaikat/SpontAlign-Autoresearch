---
name: sa-econ-design-economic-inference
description: "Use when you need to align economic uncertainty with sampling and assignment."
---

# Design dependence-aware economic inference

## Inputs and scope

Start from the economic question, available data/code, institutions and prior decisions. Infer routine defaults and record them. Ask only for indispensable intent, access or authorization. Read [the economics scientific contract](references/econ-scientific-contract.md) and [shared execution contract](references/research-contract.md). Define affected people and the decision that this study could change.

Read [the method decision card](references/method-decision-card.md) before choosing the design, estimand or computational method.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Identify independent assignment or sampling units, repeated observations and common shocks.
2. Choose heteroskedastic, clustered, multiway, HAC, spatial or survey inference according to the design.
3. Record cluster counts, finite-sample corrections, bandwidth or block lengths and degrees of freedom.
4. Use a supported few-cluster or randomization method when warranted; verify its assumptions and resampling unit.
5. Check interval coverage on a design-matched synthetic case and report sensitivity to justified covariance choices.

## Checks and failure handling

- Thousands of rows do not compensate for a handful of independent policy clusters. Resampling rows destroys dependence.
- Run a tiny supported case before scale-up, preserve all failed and unfavorable outcomes, and diagnose discrepancies within a finite budget. Read the source coverage notes before inferring implementation support.
- Keep observations, causal assumptions, simulated predictions and normative welfare choices separately labeled. Examine subgroup losses and access burdens even when aggregate outcomes improve.

## Deliverable

A covariance decision record and design-level uncertainty checks. Include actual execution and evidence status, artifact identities, distributional implications, unresolved alternatives and the next discriminating action.

## Resources

- [Exact task source excerpts](references/source-excerpts.json)
- [Task source reading guide](references/source-notes.md)
- [Economic study record](templates/study-record.json)
- [Policy options record](templates/policy-options.json)
