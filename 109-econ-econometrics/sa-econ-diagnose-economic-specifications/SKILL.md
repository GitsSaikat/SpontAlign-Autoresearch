---
name: sa-econ-diagnose-economic-specifications
description: "Use when you need to distinguish specification failure from substantive economic mechanisms."
---

# Diagnose economic model specifications

## Inputs and scope

Start from the economic question, available data/code, institutions and prior decisions. Infer routine defaults and record them. Ask only for indispensable intent, access or authorization. Read [the economics scientific contract](references/econ-scientific-contract.md) and [shared execution contract](references/research-contract.md). Define affected people and the decision that this study could change.

Read [the method decision card](references/method-decision-card.md) before choosing the design, estimand or computational method.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. List plausible misspecification, selection, measurement-error and omitted-variable mechanisms.
2. Inspect residual structure, functional form, influence, collinearity and dependence against their economic implications.
3. Compare justified alternative specifications on common samples and record all tried candidates.
4. Use negative controls, omitted-variable sensitivity and known-answer simulations to target the dominant threat.
5. Revise the mechanism claim only when evidence separates it from statistical artifacts; reserve confirmation data from specification search.

## Checks and failure handling

- Diagnostic non-rejection is compatible with low power. Do not search specifications until a preferred sign appears.
- Run a tiny supported case before scale-up, preserve all failed and unfavorable outcomes, and diagnose discrepancies within a finite budget. Read the source coverage notes before inferring implementation support.
- Keep observations, causal assumptions, simulated predictions and normative welfare choices separately labeled. Examine subgroup losses and access burdens even when aggregate outcomes improve.

## Deliverable

A diagnostic decision log connecting failures to specific claim revisions. Include actual execution and evidence status, artifact identities, distributional implications, unresolved alternatives and the next discriminating action.

## Resources

- [Exact task source excerpts](references/source-excerpts.json)
- [Task source reading guide](references/source-notes.md)
- [Economic study record](templates/study-record.json)
- [Policy options record](templates/policy-options.json)
