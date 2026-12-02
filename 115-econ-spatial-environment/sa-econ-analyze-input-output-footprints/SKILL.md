---
name: sa-econ-analyze-input-output-footprints
description: "Use when you need to trace sectoral economic and environmental dependencies."
---

# Analyze input-output footprints

## Inputs and scope

Start from the economic question, available data/code, institutions and prior decisions. Infer routine defaults and record them. Ask only for indispensable intent, access or authorization. Read [the economics scientific contract](references/econ-scientific-contract.md) and [shared execution contract](references/research-contract.md). Define affected people and the decision that this study could change.

Read [the method decision card](references/method-decision-card.md) before choosing the design, estimand or computational method.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Define table year, regions, sectors, monetary units and environmental extension units.
2. Check supply/use consistency, value-added and final-demand accounting before constructing coefficients.
3. Compute supported Leontief requirements and footprints and verify dimensions and conservation identities.
4. Compare production and consumption perspectives and report aggregation and import treatment.
5. Stress technical-coefficient and price assumptions; connect footprints to distributional exposure using independently justified mappings.

## Checks and failure handling

- Static input-output multipliers assume fixed coefficients and do not estimate causal equilibrium adjustments or price responses.
- Run a tiny supported case before scale-up, preserve all failed and unfavorable outcomes, and diagnose discrepancies within a finite budget. Read the source coverage notes before inferring implementation support.
- Keep observations, causal assumptions, simulated predictions and normative welfare choices separately labeled. Examine subgroup losses and access burdens even when aggregate outcomes improve.

## Deliverable

An accounting-verified footprint study with scenario scope. Include actual execution and evidence status, artifact identities, distributional implications, unresolved alternatives and the next discriminating action.

## Resources

- [Exact task source excerpts](references/source-excerpts.json)
- [Task source reading guide](references/source-notes.md)
- [Economic study record](templates/study-record.json)
- [Policy options record](templates/policy-options.json)
