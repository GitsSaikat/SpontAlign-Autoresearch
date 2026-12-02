---
name: sa-econ-model-household-heterogeneity
description: "Use when you need to study household risk, constraints and distributional responses."
---

# Model household heterogeneity

## Inputs and scope

Start from the economic question, available data/code, institutions and prior decisions. Infer routine defaults and record them. Ask only for indispensable intent, access or authorization. Read [the economics scientific contract](references/econ-scientific-contract.md) and [shared execution contract](references/research-contract.md). Define affected people and the decision that this study could change.

Read [the method decision card](references/method-decision-card.md) before choosing the design, estimand or computational method.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Define household types, income risk, assets, borrowing constraints, lifecycle and population weights.
2. Link calibration moments and parameters to actual data and identify unsupported degrees of freedom.
3. Solve household decisions, update distributions and verify mass conservation, tails and constrained behavior.
4. Check convergence under state-grid, shock and simulation refinement.
5. Compare responses across assets, income and demographic groups; distinguish calibrated simulation from identified causal effects.

## Checks and failure handling

- A representative-agent average can conceal constrained households. Simulated type shares require documented population interpretation.
- Run a tiny supported case before scale-up, preserve all failed and unfavorable outcomes, and diagnose discrepancies within a finite budget. Read the source coverage notes before inferring implementation support.
- Keep observations, causal assumptions, simulated predictions and normative welfare choices separately labeled. Examine subgroup losses and access burdens even when aggregate outcomes improve.

## Deliverable

A household/distribution model with calibration lineage and group-specific responses. Include actual execution and evidence status, artifact identities, distributional implications, unresolved alternatives and the next discriminating action.

## Resources

- [Exact task source excerpts](references/source-excerpts.json)
- [Task source reading guide](references/source-notes.md)
- [Economic study record](templates/study-record.json)
- [Policy options record](templates/policy-options.json)
