---
name: sa-econ-design-dsge-model-studies
description: "Use when you need to specify and verify DSGE model experiments."
---

# Design DSGE studies

## Inputs and scope

Start from the economic question, available data/code, institutions and prior decisions. Infer routine defaults and record them. Ask only for indispensable intent, access or authorization. Read [the economics scientific contract](references/econ-scientific-contract.md) and [shared execution contract](references/research-contract.md). Define affected people and the decision that this study could change.

Read [the method decision card](references/method-decision-card.md) before choosing the design, estimand or computational method.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Write equilibrium equations, timing, shock processes, measurement equations and parameter domains.
2. Map observables to data transformations and units and distinguish calibrated from estimated parameters.
3. Inspect detailed installed solver documentation; the supplied Dynare snapshot is a manual landing page and does not establish command syntax.
4. Check steady-state residuals, determinacy, identification and filtering or likelihood conventions on a small supported example.
5. Compare forecasts or counterfactuals under alternative priors, closure and shock identification with recorded uncertainty.

## Checks and failure handling

- A solvable linearization is not evidence of parameter identification or empirical adequacy. Do not run an undocumented Dynare command from this snapshot.
- Run a tiny supported case before scale-up, preserve all failed and unfavorable outcomes, and diagnose discrepancies within a finite budget. Read the source coverage notes before inferring implementation support.
- Keep observations, causal assumptions, simulated predictions and normative welfare choices separately labeled. Examine subgroup losses and access burdens even when aggregate outcomes improve.

## Deliverable

A model specification, verified implementation plan and explicit evidence status. Include actual execution and evidence status, artifact identities, distributional implications, unresolved alternatives and the next discriminating action.

## Resources

- [Exact task source excerpts](references/source-excerpts.json)
- [Task source reading guide](references/source-notes.md)
- [Economic study record](templates/study-record.json)
- [Policy options record](templates/policy-options.json)
