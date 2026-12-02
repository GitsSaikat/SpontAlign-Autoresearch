---
name: sa-econ-study-forecast-instability
description: "Use when you need to diagnose revisions, regime changes and forecast ranking reversals."
---

# Study economic forecast instability

## Inputs and scope

Start from the economic question, available data/code, institutions and prior decisions. Infer routine defaults and record them. Ask only for indispensable intent, access or authorization. Read [the economics scientific contract](references/econ-scientific-contract.md) and [shared execution contract](references/research-contract.md). Define affected people and the decision that this study could change.

Read [the method decision card](references/method-decision-card.md) before choosing the design, estimand or computational method.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Preserve a complete forecast-origin ledger with vintages, model identities and all candidate outcomes.
2. Decompose errors by horizon, revision status, cycle phase, group and release pattern.
3. Compare loss differences with uncertainty that respects overlapping horizons and time dependence.
4. Run prespecified stress, break and alternative-vintage analyses without retuning on the final evaluation window.
5. Identify whether failure comes from information timing, structural change, measurement revisions or model misspecification and design a discriminating follow-up.

## Checks and failure handling

- A retrospective regime partition is exploratory unless fixed independently. Repeated forecast comparisons require a selection-aware interpretation.
- Run a tiny supported case before scale-up, preserve all failed and unfavorable outcomes, and diagnose discrepancies within a finite budget. Read the source coverage notes before inferring implementation support.
- Keep observations, causal assumptions, simulated predictions and normative welfare choices separately labeled. Examine subgroup losses and access burdens even when aggregate outcomes improve.

## Deliverable

A ranking-stability report and a concrete repair or next test. Include actual execution and evidence status, artifact identities, distributional implications, unresolved alternatives and the next discriminating action.

## Resources

- [Exact task source excerpts](references/source-excerpts.json)
- [Task source reading guide](references/source-notes.md)
- [Economic study record](templates/study-record.json)
- [Policy options record](templates/policy-options.json)
