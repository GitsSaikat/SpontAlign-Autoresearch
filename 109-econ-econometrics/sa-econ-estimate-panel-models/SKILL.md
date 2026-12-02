---
name: sa-econ-estimate-panel-models
description: "Use when you need to separate within-unit variation from between-unit comparisons."
---

# Estimate economic panel models

## Inputs and scope

Start from the economic question, available data/code, institutions and prior decisions. Infer routine defaults and record them. Ask only for indispensable intent, access or authorization. Read [the economics scientific contract](references/econ-scientific-contract.md) and [shared execution contract](references/research-contract.md). Define affected people and the decision that this study could change.

Read [the method decision card](references/method-decision-card.md) before choosing the design, estimand or computational method.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Define entity and time indexes, variation of interest and target coefficient.
2. Compare pooled, within, first-difference and random-effects assumptions using the institutional process.
3. Check absorbed variables, disconnected effects, singleton handling and changes in identifying sample.
4. Assess serial and cross-sectional dependence and choose justified clustered or other supported covariance.
5. Compare estimates on matched cohorts and explain which variation identifies each result.

## Checks and failure handling

- Fixed effects do not remove time-varying confounding. A Hausman-style test cannot establish all exogeneity assumptions.
- Run a tiny supported case before scale-up, preserve all failed and unfavorable outcomes, and diagnose discrepancies within a finite budget. Read the source coverage notes before inferring implementation support.
- Keep observations, causal assumptions, simulated predictions and normative welfare choices separately labeled. Examine subgroup losses and access burdens even when aggregate outcomes improve.

## Deliverable

A panel identification and estimation comparison with sample accounting. Include actual execution and evidence status, artifact identities, distributional implications, unresolved alternatives and the next discriminating action.

## Resources

- [Exact task source excerpts](references/source-excerpts.json)
- [Task source reading guide](references/source-notes.md)
- [Economic study record](templates/study-record.json)
- [Policy options record](templates/policy-options.json)
