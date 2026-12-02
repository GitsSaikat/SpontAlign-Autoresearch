---
name: sa-econ-analyze-causal-sensitivity
description: "Use when you need to quantify how identifying-assumption violations change conclusions."
---

# Analyze causal sensitivity and partial identification

## Inputs and scope

Start from the economic question, available data/code, institutions and prior decisions. Infer routine defaults and record them. Ask only for indispensable intent, access or authorization. Read [the economics scientific contract](references/econ-scientific-contract.md) and [shared execution contract](references/research-contract.md). Define affected people and the decision that this study could change.

Read [the method decision card](references/method-decision-card.md) before choosing the design, estimand or computational method.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Identify the assumption that matters most for the preferred claim: trends, omitted confounding, exclusion or support.
2. Select a documented sensitivity model matching the estimator and coefficient/covariance ordering.
3. Calibrate plausible violations using institutional knowledge, observed covariate benchmarks or prespecified bounds.
4. Calculate adjusted estimates or identified sets over the declared range; report the breakdown value for the substantive conclusion.
5. Present conclusions conditional on each assumption and define which new evidence could narrow uncertainty.

## Checks and failure handling

- A sensitivity parameter is a scientific assumption, not an estimated probability that causality holds. Do not cherry-pick its range after seeing the answer.
- Run a tiny supported case before scale-up, preserve all failed and unfavorable outcomes, and diagnose discrepancies within a finite budget. Read the source coverage notes before inferring implementation support.
- Keep observations, causal assumptions, simulated predictions and normative welfare choices separately labeled. Examine subgroup losses and access burdens even when aggregate outcomes improve.

## Deliverable

A sensitivity frontier with assumptions, calibration and decision thresholds. Include actual execution and evidence status, artifact identities, distributional implications, unresolved alternatives and the next discriminating action.

## Resources

- [Exact task source excerpts](references/source-excerpts.json)
- [Task source reading guide](references/source-notes.md)
- [Economic study record](templates/study-record.json)
- [Policy options record](templates/policy-options.json)
