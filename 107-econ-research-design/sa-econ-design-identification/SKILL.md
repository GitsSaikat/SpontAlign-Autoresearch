---
name: sa-econ-design-identification
description: "Use when you need to choose credible variation for an economic estimand."
---

# Design an economic identification strategy

## Inputs and scope

Start from the economic question, available data/code, institutions and prior decisions. Infer routine defaults and record them. Ask only for indispensable intent, access or authorization. Read [the economics scientific contract](references/econ-scientific-contract.md) and [shared execution contract](references/research-contract.md). Define affected people and the decision that this study could change.

Read [the method decision card](references/method-decision-card.md) before choosing the design, estimand or computational method.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Specify the counterfactual intervention, target population, outcome horizon and estimand.
2. Draw the assignment and observation processes; distinguish confounders, mediators, colliders and selection variables.
3. Compare randomized, natural-experiment, panel, IV and cutoff designs against the actual institutional variation.
4. List each identifying assumption, its institutional justification, observable implication and failure consequence.
5. Predefine negative controls, sensitivity ranges, inference units and what remains estimable if point identification fails.

## Checks and failure handling

- Statistical refutation tests cannot prove exclusion, parallel trends or absence of unobserved confounding.
- Run a tiny supported case before scale-up, preserve all failed and unfavorable outcomes, and diagnose discrepancies within a finite budget. Read the source coverage notes before inferring implementation support.
- Keep observations, causal assumptions, simulated predictions and normative welfare choices separately labeled. Examine subgroup losses and access burdens even when aggregate outcomes improve.

## Deliverable

An identification memo linking assumptions to diagnostics and fallback claims. Include actual execution and evidence status, artifact identities, distributional implications, unresolved alternatives and the next discriminating action.

## Resources

- [Exact task source excerpts](references/source-excerpts.json)
- [Task source reading guide](references/source-notes.md)
- [Economic study record](templates/study-record.json)
- [Policy options record](templates/policy-options.json)
