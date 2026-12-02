---
name: sa-ss-encode-policy-rules
description: "Use when you need to represent documented tax-benefit rules with explicit entities and dates."
---

# Encode policy institutions as executable rules

## Inputs and scope

Start from the researcher’s question and available project materials. Recover the population, unit, prior decisions, authorized resources and relevant evidence. Infer routine defaults and record them; ask only for indispensable missing intent or access. Read [the scientific contract](references/ss-scientific-contract.md) and [shared execution contract](references/research-contract.md).

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Define the jurisdiction, legal sources, effective dates and household/tax-unit/person entities.
2. Map documented variables, parameters, periods and dependencies to the policy question.
3. Implement supported rule components using the selected country package and inspected callable definitions.
4. Create boundary cases around ages, income thresholds, rounding and period transitions.
5. Trace outputs back to rule inputs and preserve tests with legal-source references.

## Checks and failure handling

- A coded rule must match the relevant entity and effective period; inspect the supported formula interface before writing callable code.
- Preserve original observations, rejected explanations and all completed outcomes. Diagnose discrepancies within the declared budget and record changes to the question, measurement or assumptions.
- Verify the selected documented operation on a small case before scale-up. Keep simulated, source-inspected, structurally checked and actually executed evidence separately labeled.

## Deliverable

A dated rule specification, entity model, traced examples and boundary-case tests. Include the evidence status, source/analysis identities, decision record and next discriminating action.

## Resources

- [Exact task source excerpts](references/source-excerpts.json)
- [Source reading guide](references/source-notes.md)
- [Scientific study record](templates/study-record.json)
