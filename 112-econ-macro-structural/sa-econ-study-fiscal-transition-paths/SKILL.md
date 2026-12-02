---
name: sa-econ-study-fiscal-transition-paths
description: "Use when you need to analyze overlapping-generations fiscal reforms."
---

# Study fiscal transition paths

## Inputs and scope

Start from the economic question, available data/code, institutions and prior decisions. Infer routine defaults and record them. Ask only for indispensable intent, access or authorization. Read [the economics scientific contract](references/econ-scientific-contract.md) and [shared execution contract](references/research-contract.md). Define affected people and the decision that this study could change.

Read [the method decision card](references/method-decision-card.md) before choosing the design, estimand or computational method.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Define cohorts, demographics, ability groups, taxes, government budget and reform financing.
2. Calibrate baseline moments and reconcile household, firm and government accounting.
3. Solve steady state and transition paths with declared boundary conditions and convergence criteria.
4. Check Euler errors, market clearing, budget balance and sensitivity to horizon and initial distribution.
5. Compare cohort and ability-specific welfare under alternative closures and behavioral parameters.

## Checks and failure handling

- Long-run gains can coexist with transition losses. A fiscal reform comparison needs the financing rule and lifetime welfare convention.
- Run a tiny supported case before scale-up, preserve all failed and unfavorable outcomes, and diagnose discrepancies within a finite budget. Read the source coverage notes before inferring implementation support.
- Keep observations, causal assumptions, simulated predictions and normative welfare choices separately labeled. Examine subgroup losses and access burdens even when aggregate outcomes improve.

## Deliverable

A baseline/reform transition comparison with cohort incidence and accounting checks. Include actual execution and evidence status, artifact identities, distributional implications, unresolved alternatives and the next discriminating action.

## Resources

- [Exact task source excerpts](references/source-excerpts.json)
- [Task source reading guide](references/source-notes.md)
- [Economic study record](templates/study-record.json)
- [Policy options record](templates/policy-options.json)
