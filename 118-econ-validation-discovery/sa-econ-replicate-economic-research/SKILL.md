---
name: sa-econ-replicate-economic-research
description: "Use when you need to reproduce economic findings and explain discrepancies."
---

# Replicate economic research

## Inputs and scope

Start from the economic question, available data/code, institutions and prior decisions. Infer routine defaults and record them. Ask only for indispensable intent, access or authorization. Read [the economics scientific contract](references/econ-scientific-contract.md) and [shared execution contract](references/research-contract.md). Define affected people and the decision that this study could change.

Read [the method decision card](references/method-decision-card.md) before choosing the design, estimand or computational method.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Recover original data rights, versions, code, transformations, sample rules and published estimands.
2. Reproduce tables with actual commands and retain raw output and dependency identities.
3. Reconcile defaults for dropped observations, fixed effects, weights, covariance, degrees of freedom and rounding.
4. Compare key results with an independently expressed small calculation or supported second implementation.
5. Classify discrepancies as data, implementation, numerical, inference or substantive and preserve all attempts.

## Checks and failure handling

- Agreement between two interfaces sharing the same algorithm is weaker than an independent calculation. Never invent missing replication inputs.
- Run a tiny supported case before scale-up, preserve all failed and unfavorable outcomes, and diagnose discrepancies within a finite budget. Read the source coverage notes before inferring implementation support.
- Keep observations, causal assumptions, simulated predictions and normative welfare choices separately labeled. Examine subgroup losses and access burdens even when aggregate outcomes improve.

## Deliverable

A replication dossier with numerical comparisons and discrepancy attribution. Include actual execution and evidence status, artifact identities, distributional implications, unresolved alternatives and the next discriminating action.

## Resources

- [Exact task source excerpts](references/source-excerpts.json)
- [Task source reading guide](references/source-notes.md)
- [Economic study record](templates/study-record.json)
- [Policy options record](templates/policy-options.json)
