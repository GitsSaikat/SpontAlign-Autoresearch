---
name: sa-bio-perform-biological-inference
description: "Use when you need to estimate biological effects with uncertainty and dependence-aware diagnostics."
---

# Perform biological statistical inference

## Inputs and scope

Recover the biological question, organism/context, existing evidence, code/data, prior decisions and resource budget. Infer routine defaults and record assumptions; ask only for indispensable intent, access or authorization. Read [the biology scientific contract](references/bio-scientific-contract.md), [shared execution contract](references/research-contract.md) and [method decision card](references/method-decision-card.md). Define the explanation or scientific decision this study could change.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Define effect and comparison, independent units, design covariates and likelihood assumptions.
2. Fit a justified frequentist or Bayesian model with explicit contrasts or priors and diagnostic criteria.
3. Inspect identifiability, residuals, convergence, calibration and sensitivity to nuisance and prior choices.
4. Account for dependence, searched outcomes and multiple testing; report effect sizes and practical uncertainty.
5. Compare plausible alternative models and retain null, adverse and inconclusive conclusions.

## Checks and failure handling

- A small p-value, high posterior probability or successful sampler does not prove mechanism or biological importance.
- Verify a tiny supported case before scaling. Declare time, memory, candidate and precision caps; allow at most two diagnosed retries per new configuration within the total budget. Preserve failed, adverse and inconclusive results and record amendments.
- Keep biological and technical replication distinct. Separate source/API correctness, numerical verification, assay validity, association, causal identification and independent mechanistic confirmation.

## Deliverable

An effect/inference report with assumptions, diagnostics and claim scope. Save actual commands, versions, resources, raw evidence, artifact identities, uncertainty, unresolved alternatives and one next discriminating action.

## Resources

- [Exact task source excerpts](references/source-excerpts.json)
- [Task source reading guide](references/source-notes.md)
- [Biological study record](templates/study-record.json)
- [Mechanism and measurement record](templates/biological-model.json)
