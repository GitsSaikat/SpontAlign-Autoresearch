---
name: sa-econ-study-economic-robust-decisions
description: "Use when you need to choose economic actions under uncertain parameters and models."
---

# Study robust economic decisions

## Inputs and scope

Start from the economic question, available data/code, institutions and prior decisions. Infer routine defaults and record them. Ask only for indispensable intent, access or authorization. Read [the economics scientific contract](references/econ-scientific-contract.md) and [shared execution contract](references/research-contract.md). Define affected people and the decision that this study could change.

Read [the method decision card](references/method-decision-card.md) before choosing the design, estimand or computational method.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Define feasible actions, uncertain states, probability evidence and the economic loss or welfare criterion.
2. Compare transparent baseline actions before stochastic, robust or minimax-regret formulations.
3. Construct scenarios that reflect plausible dependence and tail risk and separate uncertain evidence from normative aversion.
4. Evaluate policies on independent scenarios and report constraint violations, regret and group-specific harms.
5. Identify value of information and a monitoring rule that could change the action.

## Checks and failure handling

- A scenario optimum can overfit a chosen scenario set. Robustness to specified shocks does not cover all model uncertainty.
- Run a tiny supported case before scale-up, preserve all failed and unfavorable outcomes, and diagnose discrepancies within a finite budget. Read the source coverage notes before inferring implementation support.
- Keep observations, causal assumptions, simulated predictions and normative welfare choices separately labeled. Examine subgroup losses and access burdens even when aggregate outcomes improve.

## Deliverable

A decision frontier and an evidence-linked update rule. Include actual execution and evidence status, artifact identities, distributional implications, unresolved alternatives and the next discriminating action.

## Resources

- [Exact task source excerpts](references/source-excerpts.json)
- [Task source reading guide](references/source-notes.md)
- [Economic study record](templates/study-record.json)
- [Policy options record](templates/policy-options.json)
