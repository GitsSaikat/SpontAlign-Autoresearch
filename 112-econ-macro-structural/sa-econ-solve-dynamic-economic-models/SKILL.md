---
name: sa-econ-solve-dynamic-economic-models
description: "Use when you need to solve economic decision problems with verified numerical accuracy."
---

# Solve dynamic economic models

## Inputs and scope

Start from the economic question, available data/code, institutions and prior decisions. Infer routine defaults and record them. Ask only for indispensable intent, access or authorization. Read [the economics scientific contract](references/econ-scientific-contract.md) and [shared execution contract](references/research-contract.md). Define affected people and the decision that this study could change.

Read [the method decision card](references/method-decision-card.md) before choosing the design, estimand or computational method.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Specify states, controls, transition law, preferences, constraints and boundary behavior.
2. Choose a documented discretization and dynamic-programming algorithm; define convergence and feasibility tolerances.
3. Compare the solution against a tractable special case and verify policy monotonicity only where theory predicts it.
4. Report Bellman or Euler residuals across states, including constrained regions, and refine grids and integration.
5. Simulate with fixed seeds and separate approximation error, solver error and sampling variation before comparative statics.

## Checks and failure handling

- A small iteration difference is not a global solution-error bound. Check off-grid and occasionally binding constraints.
- Run a tiny supported case before scale-up, preserve all failed and unfavorable outcomes, and diagnose discrepancies within a finite budget. Read the source coverage notes before inferring implementation support.
- Keep observations, causal assumptions, simulated predictions and normative welfare choices separately labeled. Examine subgroup losses and access burdens even when aggregate outcomes improve.

## Deliverable

A verified policy function, residual map and refinement evidence. Include actual execution and evidence status, artifact identities, distributional implications, unresolved alternatives and the next discriminating action.

## Resources

- [Exact task source excerpts](references/source-excerpts.json)
- [Task source reading guide](references/source-notes.md)
- [Economic study record](templates/study-record.json)
- [Policy options record](templates/policy-options.json)
