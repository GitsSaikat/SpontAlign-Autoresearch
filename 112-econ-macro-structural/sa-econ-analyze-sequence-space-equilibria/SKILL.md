---
name: sa-econ-analyze-sequence-space-equilibria
description: "Use when you need to study heterogeneous-agent equilibrium responses using sequence-space methods."
---

# Analyze sequence-space equilibria

## Inputs and scope

Start from the economic question, available data/code, institutions and prior decisions. Infer routine defaults and record them. Ask only for indispensable intent, access or authorization. Read [the economics scientific contract](references/econ-scientific-contract.md) and [shared execution contract](references/research-contract.md). Define affected people and the decision that this study could change.

Read [the method decision card](references/method-decision-card.md) before choosing the design, estimand or computational method.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Define blocks, unknowns, targets, timing and equilibrium closure before differentiation.
2. Find a steady state and check household, distribution, resource and market-clearing residuals.
3. Compute sequence-space Jacobians and compare selected derivatives against finite perturbations.
4. Solve transition responses and examine horizon, terminal-condition and nonlinear-size sensitivity.
5. Report aggregate and distributional responses with explicit closure, shock units and local-approximation scope.

## Checks and failure handling

- Local linear responses need a magnitude check before interpreting large reforms. A converged aggregate can hide a drifting household distribution.
- Run a tiny supported case before scale-up, preserve all failed and unfavorable outcomes, and diagnose discrepancies within a finite budget. Read the source coverage notes before inferring implementation support.
- Keep observations, causal assumptions, simulated predictions and normative welfare choices separately labeled. Examine subgroup losses and access burdens even when aggregate outcomes improve.

## Deliverable

A block and closure map, derivative checks and equilibrium-response dossier. Include actual execution and evidence status, artifact identities, distributional implications, unresolved alternatives and the next discriminating action.

## Resources

- [Exact task source excerpts](references/source-excerpts.json)
- [Task source reading guide](references/source-notes.md)
- [Economic study record](templates/study-record.json)
- [Policy options record](templates/policy-options.json)
