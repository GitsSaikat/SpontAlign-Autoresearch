---
name: sa-ss-audit-policy-entity-mappings
description: "Use when you need to verify household and tax-unit identities in policy analysis."
---

# Audit household and policy entity mappings

## Inputs and scope

Start from the researcher’s question and available project materials. Recover the population, unit, prior decisions, authorized resources and relevant evidence. Infer routine defaults and record them; ask only for indispensable missing intent or access. Read [the scientific contract](references/ss-scientific-contract.md) and [shared execution contract](references/research-contract.md).

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Recover original person, household and tax-unit identifiers and source definitions.
2. Inspect the bundled PolicyEngine household-size and tax-unit-identifier definitions at their recorded revision.
3. Build explicit person-to-entity mappings and check missing, duplicate and inconsistent memberships.
4. Compare household sizes and tax-unit partitions on hand-constructed cases.
5. Preserve verified mappings as input contracts for separately documented policy simulations.

## Checks and failure handling

- Use the supplied PolicyEngine subset for identity and household-size reasoning; its records are not evidence for a complete reform execution interface.
- Preserve original observations, rejected explanations and all completed outcomes. Diagnose discrepancies within the declared budget and record changes to the question, measurement or assumptions.
- Verify the selected documented operation on a small case before scale-up. Keep simulated, source-inspected, structurally checked and actually executed evidence separately labeled.

## Deliverable

An entity-mapping contract, hand-checked cases and policy-input audit. Include the evidence status, source/analysis identities, decision record and next discriminating action.

## Resources

- [Exact task source excerpts](references/source-excerpts.json)
- [Source reading guide](references/source-notes.md)
- [Scientific study record](templates/study-record.json)
