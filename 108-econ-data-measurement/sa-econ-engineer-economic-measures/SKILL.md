---
name: sa-econ-engineer-economic-measures
description: "Use when you need to construct economic features and text measurements without timing leakage."
---

# Engineer interpretable economic measures

## Inputs and scope

Start from the economic question, available data/code, institutions and prior decisions. Infer routine defaults and record them. Ask only for indispensable intent, access or authorization. Read [the economics scientific contract](references/econ-scientific-contract.md) and [shared execution contract](references/research-contract.md). Define affected people and the decision that this study could change.

Read [the method decision card](references/method-decision-card.md) before choosing the design, estimand or computational method.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Link each feature or text-derived measure to an economic construct, behavioral hypothesis and source.
2. Declare units, price basis, availability time, aggregation window and whether the transformation is learned.
3. Fit learned transformations inside development folds and use as-of joins for macro, firm and policy-text inputs.
4. Validate proxy meaning against independent annotated or administrative examples and examine group-dependent measurement error.
5. Compare feature families on matched samples and ablate proxy choices; route general formatting and feature operations to the existing DGV specialists when installed.

## Checks and failure handling

- Predictive importance does not establish a causal channel. Future revisions, target encoding and post-treatment text can leak the outcome.
- Run a tiny supported case before scale-up, preserve all failed and unfavorable outcomes, and diagnose discrepancies within a finite budget. Read the source coverage notes before inferring implementation support.
- Keep observations, causal assumptions, simulated predictions and normative welfare choices separately labeled. Examine subgroup losses and access burdens even when aggregate outcomes improve.

## Deliverable

A feature/construct dictionary, timing lineage and measurement-validity checks. Include actual execution and evidence status, artifact identities, distributional implications, unresolved alternatives and the next discriminating action.

## Resources

- [Exact task source excerpts](references/source-excerpts.json)
- [Task source reading guide](references/source-notes.md)
- [Economic study record](templates/study-record.json)
- [Policy options record](templates/policy-options.json)
