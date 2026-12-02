---
name: sa-fin-audit-financial-universes
description: "Use when you need to detect survivorship and entity-selection bias in finance datasets."
---

# Audit financial universes and selection

## Inputs and scope

Start from the financial question, institutional setting, affected people, available data/code and prior decisions. Infer routine defaults and record assumptions; ask only for indispensable intent, access or authorization. Read [the finance scientific contract](references/fin-scientific-contract.md), [shared execution contract](references/research-contract.md) and [method decision card](references/method-decision-card.md). Define the scientific or institutional decision this study could change.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Define the investable or affected population as of each date rather than from current constituents.
2. Audit delistings, bankruptcies, identifier changes, inactive funds, revised membership and missing firms.
3. Check how filters, joins and availability requirements change the cohort and its risk/size composition.
4. Compare results on matched and broader supported populations, retaining missing-outcome assumptions.
5. Report which findings depend on survivor selection and which transfer to the intended population.

## Checks and failure handling

- Current constituents are not a historical investable universe. Missing delisting returns can distort both performance and risk.
- Verify a tiny supported case before scale-up. Diagnose discrepancies within declared time/cost/candidate caps and at most two diagnosed retries for a new configuration. Preserve failed, adverse and inconclusive outcomes and record amendments.
- Separate measurements, causal assumptions, conditional model predictions and normative judgments. Examine effects on affected people, essential services and public risk even when private returns improve.

## Deliverable

A cohort-flow and survivorship audit with bounded result comparisons. Record actual commands, versions, resources, evidence level, artifact identities, unresolved alternatives and the next discriminating action.

## Resources

- [Exact task source excerpts](references/source-excerpts.json)
- [Task source reading guide](references/source-notes.md)
- [Financial study record](templates/study-record.json)
- [Institutional policy options record](templates/policy-options.json)
