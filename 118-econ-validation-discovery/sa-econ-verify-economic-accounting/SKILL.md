---
name: sa-econ-verify-economic-accounting
description: "Use when you need to check economic results against accounting identities and unit transformations."
---

# Verify economic accounting and invariances

## Inputs and scope

Start from the economic question, available data/code, institutions and prior decisions. Infer routine defaults and record them. Ask only for indispensable intent, access or authorization. Read [the economics scientific contract](references/econ-scientific-contract.md) and [shared execution contract](references/research-contract.md). Define affected people and the decision that this study could change.

Read [the method decision card](references/method-decision-card.md) before choosing the design, estimand or computational method.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. List identities implied by definitions, including budgets, market clearing, probability mass and population totals.
2. Build tiny hand-computable fixtures for unit conversion, weighting, taxation or equilibrium as relevant.
3. Test invariance or predictable scaling under currency rebasing, identifier relabeling, row order and equivalent parameterizations.
4. Use tolerances tied to units and numerical scale and preserve residuals and failed cases.
5. Trace discrepancies to the first transformation that violates meaning and rerun only affected downstream analyses.

## Checks and failure handling

- An accounting identity is necessary for many models but does not establish causal or behavioral validity. Avoid asserting invariance where the transformation changes the estimand.
- Run a tiny supported case before scale-up, preserve all failed and unfavorable outcomes, and diagnose discrepancies within a finite budget. Read the source coverage notes before inferring implementation support.
- Keep observations, causal assumptions, simulated predictions and normative welfare choices separately labeled. Examine subgroup losses and access burdens even when aggregate outcomes improve.

## Deliverable

An executable identity/invariance record and resolved or bounded discrepancies. Include actual execution and evidence status, artifact identities, distributional implications, unresolved alternatives and the next discriminating action.

## Resources

- [Exact task source excerpts](references/source-excerpts.json)
- [Task source reading guide](references/source-notes.md)
- [Economic study record](templates/study-record.json)
- [Policy options record](templates/policy-options.json)
