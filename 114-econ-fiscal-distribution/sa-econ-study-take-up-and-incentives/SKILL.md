---
name: sa-econ-study-take-up-and-incentives
description: "Use when you need to analyze benefit participation, effective tax rates and behavioral margins."
---

# Study take-up and work incentives

## Inputs and scope

Start from the economic question, available data/code, institutions and prior decisions. Infer routine defaults and record them. Ask only for indispensable intent, access or authorization. Read [the economics scientific contract](references/econ-scientific-contract.md) and [shared execution contract](references/research-contract.md). Define affected people and the decision that this study could change.

Read [the method decision card](references/method-decision-card.md) before choosing the design, estimand or computational method.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Map eligibility, application burdens, benefit interactions and payment timing for representative households.
2. Compute disposable-income schedules and supported marginal tax rates, checking cliffs and finite-difference step sizes.
3. Distinguish participation, intensive-margin labor response and administrative take-up mechanisms.
4. Compare mechanical scenarios with externally justified behavioral elasticities and transparent uncertainty.
5. Investigate exclusion errors and low-income losses before proposing simplification or incentive changes.

## Checks and failure handling

- A negative modeled incentive does not demonstrate an observed labor response. Missing nonparticipation data prevents claiming universal take-up.
- Run a tiny supported case before scale-up, preserve all failed and unfavorable outcomes, and diagnose discrepancies within a finite budget. Read the source coverage notes before inferring implementation support.
- Keep observations, causal assumptions, simulated predictions and normative welfare choices separately labeled. Examine subgroup losses and access burdens even when aggregate outcomes improve.

## Deliverable

A schedule and mechanism audit with reform alternatives. Include actual execution and evidence status, artifact identities, distributional implications, unresolved alternatives and the next discriminating action.

## Resources

- [Exact task source excerpts](references/source-excerpts.json)
- [Task source reading guide](references/source-notes.md)
- [Economic study record](templates/study-record.json)
- [Policy options record](templates/policy-options.json)
