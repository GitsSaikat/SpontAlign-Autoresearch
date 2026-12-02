---
name: sa-ss-study-nonresponse-and-attrition
description: "Use when you need to evaluate how observation selection changes social research conclusions."
---

# Study nonresponse, attrition and coverage

## Inputs and scope

Start from the researcher’s question and available project materials. Recover the population, unit, prior decisions, authorized resources and relevant evidence. Infer routine defaults and record them; ask only for indispensable missing intent or access. Read [the scientific contract](references/ss-scientific-contract.md) and [shared execution contract](references/research-contract.md).

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Map eligibility, contact, participation, item response and follow-up as separate selection stages.
2. Compare observed response patterns against frame variables and previous waves.
3. Specify weighting, imputation or sensitivity scenarios for the relevant missingness mechanism.
4. Track treatment-dependent and subgroup-dependent attrition using assignment-aware denominators.
5. Report how conclusions change across justified scenarios and distinguish observed diagnostics from identifying assumptions.

## Checks and failure handling

- An imputation model and a response weight address different parts of selection; record their joint target and avoid counting their corrections twice.
- Preserve original observations, rejected explanations and all completed outcomes. Diagnose discrepancies within the declared budget and record changes to the question, measurement or assumptions.
- Verify the selected documented operation on a small case before scale-up. Keep simulated, source-inspected, structurally checked and actually executed evidence separately labeled.

## Deliverable

A response-flow table, attrition diagnostics and a scenario-based sensitivity analysis. Include the evidence status, source/analysis identities, decision record and next discriminating action.

## Resources

- [Exact task source excerpts](references/source-excerpts.json)
- [Source reading guide](references/source-notes.md)
- [Scientific study record](templates/study-record.json)
