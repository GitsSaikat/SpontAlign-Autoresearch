---
name: sa-econ-build-economic-panels
description: "Use when you need to construct panels with transparent cohort and timing semantics."
---

# Build analysis-ready economic panels

## Inputs and scope

Start from the economic question, available data/code, institutions and prior decisions. Infer routine defaults and record them. Ask only for indispensable intent, access or authorization. Read [the economics scientific contract](references/econ-scientific-contract.md) and [shared execution contract](references/research-contract.md). Define affected people and the decision that this study could change.

Read [the method decision card](references/method-decision-card.md) before choosing the design, estimand or computational method.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Define stable entity identifiers, time index, treatment timing and expected row grain.
2. Audit duplicate keys, entry, exit, entity mergers, boundary changes and implicit missing periods.
3. Validate join cardinalities and report sample counts and weighted totals at every transformation.
4. Construct lags and leads within entity and actual time; label imputation and missingness mechanisms.
5. Compare balanced and unbalanced cohorts under the same target estimand and retain attrition diagnostics.

## Checks and failure handling

- Row shifts are not time lags when periods are missing. A balanced panel can select a different population.
- Run a tiny supported case before scale-up, preserve all failed and unfavorable outcomes, and diagnose discrepancies within a finite budget. Read the source coverage notes before inferring implementation support.
- Keep observations, causal assumptions, simulated predictions and normative welfare choices separately labeled. Examine subgroup losses and access burdens even when aggregate outcomes improve.

## Deliverable

A panel contract, cohort flow and transformation tests. Include actual execution and evidence status, artifact identities, distributional implications, unresolved alternatives and the next discriminating action.

## Resources

- [Exact task source excerpts](references/source-excerpts.json)
- [Task source reading guide](references/source-notes.md)
- [Economic study record](templates/study-record.json)
- [Policy options record](templates/policy-options.json)
