---
name: sa-econ-formulate-economic-planning
description: "Use when you need to translate economic allocation problems into testable optimization models."
---

# Formulate economic planning models

## Inputs and scope

Start from the economic question, available data/code, institutions and prior decisions. Infer routine defaults and record them. Ask only for indispensable intent, access or authorization. Read [the economics scientific contract](references/econ-scientific-contract.md) and [shared execution contract](references/research-contract.md). Define affected people and the decision that this study could change.

Read [the method decision card](references/method-decision-card.md) before choosing the design, estimand or computational method.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Define scarce resources, actors, decision variables, timing and implementable policy levers.
2. Write objective, units, constraints and financing, including access or minimum-service constraints where justified.
3. Classify linear, integer, nonlinear or stochastic structure and select an available compatible solver.
4. Check a hand-solvable small instance, dimensional consistency and feasibility before scale-up.
5. Compare allocations and costs across distributional requirements and uncertainty; state normative choices explicitly.

## Checks and failure handling

- An optimum is conditional on modeled objectives and constraints. Omitted implementation constraints can make a recommendation infeasible.
- Run a tiny supported case before scale-up, preserve all failed and unfavorable outcomes, and diagnose discrepancies within a finite budget. Read the source coverage notes before inferring implementation support.
- Keep observations, causal assumptions, simulated predictions and normative welfare choices separately labeled. Examine subgroup losses and access burdens even when aggregate outcomes improve.

## Deliverable

A model specification and verified allocation tradeoff study. Include actual execution and evidence status, artifact identities, distributional implications, unresolved alternatives and the next discriminating action.

## Resources

- [Exact task source excerpts](references/source-excerpts.json)
- [Task source reading guide](references/source-notes.md)
- [Economic study record](templates/study-record.json)
- [Policy options record](templates/policy-options.json)
