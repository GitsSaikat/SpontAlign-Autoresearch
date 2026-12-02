---
name: sa-econ-acquire-economic-data
description: "Use when you need to retrieve economic series with reproducible metadata."
---

# Acquire documented economic data

## Inputs and scope

Start from the economic question, available data/code, institutions and prior decisions. Infer routine defaults and record them. Ask only for indispensable intent, access or authorization. Read [the economics scientific contract](references/econ-scientific-contract.md) and [shared execution contract](references/research-contract.md). Define affected people and the decision that this study could change.

Read [the method decision card](references/method-decision-card.md) before choosing the design, estimand or computational method.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Define country, sector, population, unit, frequency and reference period before selecting indicators.
2. Inspect provider structures, dimensions, codelists and flags; preserve exact requests, pagination and retrieval time.
3. Retain raw responses and codebooks; distinguish missing, confidential, provisional, break and not-applicable flags.
4. Validate row grain, keys, denominator and joins against a small manually checked query.
5. Freeze input hashes and provider identities; assess revisions and coverage changes before cross-country or temporal comparison.

## Checks and failure handling

- Use the retained documented data interfaces and preserve their actual query, metadata and vintage definitions.
- Run a tiny supported case before scale-up, preserve all failed and unfavorable outcomes, and diagnose discrepancies within a finite budget. Read the source coverage notes before inferring implementation support.
- Keep observations, causal assumptions, simulated predictions and normative welfare choices separately labeled. Examine subgroup losses and access burdens even when aggregate outcomes improve.

## Deliverable

A frozen data snapshot, query record, metadata and coverage audit. Include actual execution and evidence status, artifact identities, distributional implications, unresolved alternatives and the next discriminating action.

## Resources

- [Exact task source excerpts](references/source-excerpts.json)
- [Task source reading guide](references/source-notes.md)
- [Economic study record](templates/study-record.json)
- [Policy options record](templates/policy-options.json)
