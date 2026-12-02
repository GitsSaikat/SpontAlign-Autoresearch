---
name: sa-econ-model-tax-benefit-reforms
description: "Use when you need to simulate tax-benefit changes under a verified jurisdiction and year."
---

# Model tax-benefit reforms

## Inputs and scope

Start from the economic question, available data/code, institutions and prior decisions. Infer routine defaults and record them. Ask only for indispensable intent, access or authorization. Read [the economics scientific contract](references/econ-scientific-contract.md) and [shared execution contract](references/research-contract.md). Define affected people and the decision that this study could change.

Read [the method decision card](references/method-decision-card.md) before choosing the design, estimand or computational method.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Define jurisdiction, effective date, tax unit, household entities and population inputs.
2. Verify current applicable rules against authoritative legal sources before operational advice; source snapshots are historical.
3. Encode baseline and reform separately and test canonical household cases and threshold boundaries.
4. Compute weighted fiscal and distributional effects while distinguishing eligibility, take-up and behavioral assumptions.
5. Reconcile aggregate revenue and household changes and compare financed alternatives with uncertainty.

## Checks and failure handling

- A US country model cannot be relabeled for another jurisdiction. Mechanical entitlement is not observed participation or a causal behavior response.
- Run a tiny supported case before scale-up, preserve all failed and unfavorable outcomes, and diagnose discrepancies within a finite budget. Read the source coverage notes before inferring implementation support.
- Keep observations, causal assumptions, simulated predictions and normative welfare choices separately labeled. Examine subgroup losses and access burdens even when aggregate outcomes improve.

## Deliverable

A dated baseline/reform simulation with legal-source and population lineage. Include actual execution and evidence status, artifact identities, distributional implications, unresolved alternatives and the next discriminating action.

## Resources

- [Exact task source excerpts](references/source-excerpts.json)
- [Task source reading guide](references/source-notes.md)
- [Economic study record](templates/study-record.json)
- [Policy options record](templates/policy-options.json)
