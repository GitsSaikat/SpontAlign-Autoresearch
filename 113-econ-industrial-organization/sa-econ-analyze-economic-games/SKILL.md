---
name: sa-econ-analyze-economic-games
description: "Use when you need to derive and challenge strategic equilibrium mechanisms."
---

# Analyze strategic economic interactions

## Inputs and scope

Start from the economic question, available data/code, institutions and prior decisions. Infer routine defaults and record them. Ask only for indispensable intent, access or authorization. Read [the economics scientific contract](references/econ-scientific-contract.md) and [shared execution contract](references/research-contract.md). Define affected people and the decision that this study could change.

Read [the method decision card](references/method-decision-card.md) before choosing the design, estimand or computational method.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Specify players, information, actions, payoffs, timing and feasible institutional rules.
2. Derive best responses and compute supported equilibria; report multiplicity and selection assumptions.
3. Check each candidate equilibrium against unilateral deviations and tractable special cases.
4. Study welfare and distribution under rule changes, including participation and incentive constraints.
5. Compare equilibrium predictions to behavior and examine learning, bounded rationality or coordination alternatives.

## Checks and failure handling

- An equilibrium existence result does not establish selection or behavioral realism. Social objectives need explicitly chosen welfare weights.
- Run a tiny supported case before scale-up, preserve all failed and unfavorable outcomes, and diagnose discrepancies within a finite budget. Read the source coverage notes before inferring implementation support.
- Keep observations, causal assumptions, simulated predictions and normative welfare choices separately labeled. Examine subgroup losses and access burdens even when aggregate outcomes improve.

## Deliverable

A verified game specification and rule-comparison study. Include actual execution and evidence status, artifact identities, distributional implications, unresolved alternatives and the next discriminating action.

## Resources

- [Exact task source excerpts](references/source-excerpts.json)
- [Task source reading guide](references/source-notes.md)
- [Economic study record](templates/study-record.json)
- [Policy options record](templates/policy-options.json)
