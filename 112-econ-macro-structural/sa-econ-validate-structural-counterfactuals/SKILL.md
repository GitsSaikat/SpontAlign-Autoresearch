---
name: sa-econ-validate-structural-counterfactuals
description: "Use when you need to challenge structural predictions before economic interpretation."
---

# Validate structural counterfactuals

## Inputs and scope

Start from the economic question, available data/code, institutions and prior decisions. Infer routine defaults and record them. Ask only for indispensable intent, access or authorization. Read [the economics scientific contract](references/econ-scientific-contract.md) and [shared execution contract](references/research-contract.md). Define affected people and the decision that this study could change.

Read [the method decision card](references/method-decision-card.md) before choosing the design, estimand or computational method.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Distinguish estimated, calibrated and assumed parameters and list moments that identify them.
2. Check baseline fit on untargeted moments and verify known special cases and accounting identities.
3. Propagate parameter and relevant model uncertainty, retaining failed solves and equilibrium multiplicity.
4. Stress closure rules, extrapolation distance, numerical grids and equilibrium selection.
5. Compare counterfactual predictions with independent historical or prospective evidence where available and bound claims to tested domains.

## Checks and failure handling

- Reproducing calibration targets is a weak validation test. Solver success does not validate behavioral assumptions.
- Run a tiny supported case before scale-up, preserve all failed and unfavorable outcomes, and diagnose discrepancies within a finite budget. Read the source coverage notes before inferring implementation support.
- Keep observations, causal assumptions, simulated predictions and normative welfare choices separately labeled. Examine subgroup losses and access burdens even when aggregate outcomes improve.

## Deliverable

A counterfactual credibility dossier with uncertainty and transfer conditions. Include actual execution and evidence status, artifact identities, distributional implications, unresolved alternatives and the next discriminating action.

## Resources

- [Exact task source excerpts](references/source-excerpts.json)
- [Task source reading guide](references/source-notes.md)
- [Economic study record](templates/study-record.json)
- [Policy options record](templates/policy-options.json)
