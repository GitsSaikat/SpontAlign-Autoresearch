---
name: sa-econ-analyze-economic-surveys
description: "Use when you need to estimate population economic quantities using survey design."
---

# Analyze complex economic surveys

## Inputs and scope

Start from the economic question, available data/code, institutions and prior decisions. Infer routine defaults and record them. Ask only for indispensable intent, access or authorization. Read [the economics scientific contract](references/econ-scientific-contract.md) and [shared execution contract](references/research-contract.md). Define affected people and the decision that this study could change.

Read [the method decision card](references/method-decision-card.md) before choosing the design, estimand or computational method.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Identify target population, inclusion probabilities, strata, PSUs, calibration and replicate-weight conventions.
2. Construct the declared survey design before estimating totals, means, poverty or domain quantities.
3. Use design-aware domain estimation rather than discarding observations needed for variance estimation.
4. Check weighted population totals, singleton PSUs, effective sample size and sensitivity to extreme weights.
5. Estimate uncertainty under the actual design and compare coverage and nonresponse across vulnerable groups.

## Checks and failure handling

- Weights are not interchangeable frequency weights. Geographic or income subsetting must preserve the relevant design structure.
- Run a tiny supported case before scale-up, preserve all failed and unfavorable outcomes, and diagnose discrepancies within a finite budget. Read the source coverage notes before inferring implementation support.
- Keep observations, causal assumptions, simulated predictions and normative welfare choices separately labeled. Examine subgroup losses and access burdens even when aggregate outcomes improve.

## Deliverable

Design-aware estimates, denominator checks and a coverage statement. Include actual execution and evidence status, artifact identities, distributional implications, unresolved alternatives and the next discriminating action.

## Resources

- [Exact task source excerpts](references/source-excerpts.json)
- [Task source reading guide](references/source-notes.md)
- [Economic study record](templates/study-record.json)
- [Policy options record](templates/policy-options.json)
