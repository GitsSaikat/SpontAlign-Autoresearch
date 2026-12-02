---
name: sa-econ-design-cutoff-study-power
description: "Use when you need to plan RD studies and multiple-cutoff comparisons."
---

# Design cutoff-study power and transport

## Inputs and scope

Start from the economic question, available data/code, institutions and prior decisions. Infer routine defaults and record them. Ask only for indispensable intent, access or authorization. Read [the economics scientific contract](references/econ-scientific-contract.md) and [shared execution contract](references/research-contract.md). Define affected people and the decision that this study could change.

Read [the method decision card](references/method-decision-card.md) before choosing the design, estimand or computational method.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Define minimum relevant effect, cutoff populations, outcome variance and expected local sample density.
2. Use pilot quantities separated from confirmation outcomes to evaluate power, bandwidth and effective local sample.
3. For multiple cutoffs, state pooling or extrapolation assumptions and verify common score and outcome scales.
4. Account for multiple comparisons and distinguish local windows from external-validity claims.
5. Choose a feasible design and report sensitivity to nuisance assumptions before collecting or accessing confirmation data.

## Checks and failure handling

- Multiple cutoffs do not automatically identify effects everywhere between them. Power is conditional on the specified design.
- Run a tiny supported case before scale-up, preserve all failed and unfavorable outcomes, and diagnose discrepancies within a finite budget. Read the source coverage notes before inferring implementation support.
- Keep observations, causal assumptions, simulated predictions and normative welfare choices separately labeled. Examine subgroup losses and access burdens even when aggregate outcomes improve.

## Deliverable

A power and cutoff-comparison plan with explicit transfer assumptions. Include actual execution and evidence status, artifact identities, distributional implications, unresolved alternatives and the next discriminating action.

## Resources

- [Exact task source excerpts](references/source-excerpts.json)
- [Task source reading guide](references/source-notes.md)
- [Economic study record](templates/study-record.json)
- [Policy options record](templates/policy-options.json)
