---
name: sa-ss-diagnose-research-designs
description: "Use when you need to compare study designs before committing research resources."
---

# Diagnose candidate research designs

## Inputs and scope

Start from the researcher’s question and available project materials. Recover the population, unit, prior decisions, authorized resources and relevant evidence. Infer routine defaults and record them; ask only for indispensable missing intent or access. Read [the scientific contract](references/ss-scientific-contract.md) and [shared execution contract](references/research-contract.md).

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Encode the population, outcomes, sampling, assignment and estimator as separate design components.
2. Simulate several plausible effect, dependence, nonresponse and measurement scenarios.
3. Measure bias, interval coverage, power and decision error against known simulated targets.
4. Vary feasible cluster counts, allocation and observation costs without tuning to one favorable data-generating process.
5. Choose a design using declared scientific and resource criteria, preserving Monte Carlo uncertainty and all candidates.

## Checks and failure handling

- Simulation conclusions are conditional on the declared data-generating scenarios; count independent assignment units when assessing precision.
- Preserve original observations, rejected explanations and all completed outcomes. Diagnose discrepancies within the declared budget and record changes to the question, measurement or assumptions.
- Verify the selected documented operation on a small case before scale-up. Keep simulated, source-inspected, structurally checked and actually executed evidence separately labeled.

## Deliverable

A design comparison, selected protocol and executable diagnostic simulations. Include the evidence status, source/analysis identities, decision record and next discriminating action.

## Resources

- [Exact task source excerpts](references/source-excerpts.json)
- [Source reading guide](references/source-notes.md)
- [Scientific study record](templates/study-record.json)
