---
name: sa-econ-compare-social-welfare
description: "Use when you need to evaluate distributional tradeoffs under explicit ethical assumptions."
---

# Compare social-welfare criteria

## Inputs and scope

Start from the economic question, available data/code, institutions and prior decisions. Infer routine defaults and record them. Ask only for indispensable intent, access or authorization. Read [the economics scientific contract](references/econ-scientific-contract.md) and [shared execution contract](references/research-contract.md). Define affected people and the decision that this study could change.

Read [the method decision card](references/method-decision-card.md) before choosing the design, estimand or computational method.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Define welfare objects: consumption, income, equivalent variation, health or other outcomes, with their time horizon.
2. Specify population weights, social weights, inequality aversion and discounting as normative choices.
3. Compare transparent criteria such as unweighted totals, priority to worse-off groups and minimum protection constraints.
4. Propagate empirical and model uncertainty separately from normative-weight sensitivity.
5. Report which policy rankings are stable, which reverse and which require an unresolved ethical or political choice.

## Checks and failure handling

- No single welfare function is value-free. A preferred egalitarian objective cannot justify suppressing contrary evidence or harms.
- Run a tiny supported case before scale-up, preserve all failed and unfavorable outcomes, and diagnose discrepancies within a finite budget. Read the source coverage notes before inferring implementation support.
- Keep observations, causal assumptions, simulated predictions and normative welfare choices separately labeled. Examine subgroup losses and access burdens even when aggregate outcomes improve.

## Deliverable

A welfare-ranking frontier with transparent value judgments and empirical uncertainty. Include actual execution and evidence status, artifact identities, distributional implications, unresolved alternatives and the next discriminating action.

## Resources

- [Exact task source excerpts](references/source-excerpts.json)
- [Task source reading guide](references/source-notes.md)
- [Economic study record](templates/study-record.json)
- [Policy options record](templates/policy-options.json)
