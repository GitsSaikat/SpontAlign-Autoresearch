---
name: sa-ss-fit-bayesian-social-models
description: "Use when you need to express social models with explicit priors and posterior checks."
---

# Fit Bayesian social-science models

## Inputs and scope

Start from the researcher’s question and available project materials. Recover the population, unit, prior decisions, authorized resources and relevant evidence. Infer routine defaults and record them; ask only for indispensable missing intent or access. Read [the scientific contract](references/ss-scientific-contract.md) and [shared execution contract](references/research-contract.md).

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Specify a generative model linking social processes, measurement and observed outcomes.
2. Choose priors on meaningful scales and simulate prior-predictive outcomes.
3. Fit with recorded initialization and sampler settings; inspect documented diagnostics and reparameterize when needed.
4. Check posterior-predictive discrepancies selected for the scientific question.
5. Compare plausible priors and model structures and report posterior decisions with their assumptions.

## Checks and failure handling

- Convergence of a sampler does not establish social validity; distinguish predictive fit, parameter identification and substantive explanation.
- Preserve original observations, rejected explanations and all completed outcomes. Diagnose discrepancies within the declared budget and record changes to the question, measurement or assumptions.
- Verify the selected documented operation on a small case before scale-up. Keep simulated, source-inspected, structurally checked and actually executed evidence separately labeled.

## Deliverable

A generative specification, priors, sampler diagnostics and posterior predictive assessment. Include the evidence status, source/analysis identities, decision record and next discriminating action.

## Resources

- [Exact task source excerpts](references/source-excerpts.json)
- [Source reading guide](references/source-notes.md)
- [Scientific study record](templates/study-record.json)
