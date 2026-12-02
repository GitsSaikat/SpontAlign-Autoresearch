---
name: sa-econ-model-economic-equilibrium
description: "Use when you need to construct and validate equilibrium or CGE scenarios."
---

# Model economic equilibrium and closure

## Inputs and scope

Start from the economic question, available data/code, institutions and prior decisions. Infer routine defaults and record them. Ask only for indispensable intent, access or authorization. Read [the economics scientific contract](references/econ-scientific-contract.md) and [shared execution contract](references/research-contract.md). Define affected people and the decision that this study could change.

Read [the method decision card](references/method-decision-card.md) before choosing the design, estimand or computational method.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Define sectors, agents, markets, accounting data and behavioral equations.
2. State numeraire, fiscal/external closure, factor mobility and slack/complementarity conditions.
3. Reconcile benchmark accounting and reproduce the baseline before policy shocks.
4. Check equilibrium residuals, scaling, multiple solutions and sensitivity to elasticities and closure.
5. Compare real outcomes, distribution and resource costs under alternative closures; preserve nonconvergent scenarios.

## Checks and failure handling

- An accounting-balanced benchmark does not identify behavioral elasticities. The collected GAMS pages do not constitute a complete calibrated CGE model.
- Run a tiny supported case before scale-up, preserve all failed and unfavorable outcomes, and diagnose discrepancies within a finite budget. Read the source coverage notes before inferring implementation support.
- Keep observations, causal assumptions, simulated predictions and normative welfare choices separately labeled. Examine subgroup losses and access burdens even when aggregate outcomes improve.

## Deliverable

A closure and calibration ledger with equilibrium checks and scenario sensitivity. Include actual execution and evidence status, artifact identities, distributional implications, unresolved alternatives and the next discriminating action.

## Resources

- [Exact task source excerpts](references/source-excerpts.json)
- [Task source reading guide](references/source-notes.md)
- [Economic study record](templates/study-record.json)
- [Policy options record](templates/policy-options.json)
