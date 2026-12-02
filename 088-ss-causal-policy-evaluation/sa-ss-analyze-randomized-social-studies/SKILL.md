---
name: sa-ss-analyze-randomized-social-studies
description: "Use when you need to estimate effects using the actual assignment mechanism."
---

# Analyze randomized social interventions

## Inputs and scope

Start from the researcher’s question and available project materials. Recover the population, unit, prior decisions, authorized resources and relevant evidence. Infer routine defaults and record them; ask only for indispensable missing intent or access. Read [the scientific contract](references/ss-scientific-contract.md) and [shared execution contract](references/research-contract.md).

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Recover original assignment, blocks, clusters and inclusion rules.
2. Define intention-to-treat estimands and assignment-based denominators before examining outcomes.
3. Fit design-appropriate difference, regression-adjusted or Horvitz-Thompson estimates.
4. Match standard errors or randomization procedures to the assignment unit and probabilities.
5. Audit attrition, compliance, spillovers and declared outcome families while preserving the primary assignment-based result.

## Checks and failure handling

- Analyze participants as assigned for the primary ITT target; post-randomization exclusions require a separately justified estimand.
- Preserve original observations, rejected explanations and all completed outcomes. Diagnose discrepancies within the declared budget and record changes to the question, measurement or assumptions.
- Verify the selected documented operation on a small case before scale-up. Keep simulated, source-inspected, structurally checked and actually executed evidence separately labeled.

## Deliverable

An assignment-audited treatment-effect report with uncertainty and all primary outcomes. Include the evidence status, source/analysis identities, decision record and next discriminating action.

## Resources

- [Exact task source excerpts](references/source-excerpts.json)
- [Source reading guide](references/source-notes.md)
- [Scientific study record](templates/study-record.json)
