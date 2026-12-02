---
name: sa-econ-estimate-instrumental-variables
description: "Use when you need to estimate an IV estimand with credible instruments and weak-identification checks."
---

# Estimate instrumental-variable effects

## Inputs and scope

Start from the economic question, available data/code, institutions and prior decisions. Infer routine defaults and record them. Ask only for indispensable intent, access or authorization. Read [the economics scientific contract](references/econ-scientific-contract.md) and [shared execution contract](references/research-contract.md). Define affected people and the decision that this study could change.

Read [the method decision card](references/method-decision-card.md) before choosing the design, estimand or computational method.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Explain relevance, exclusion, independence and the population interpretation of each proposed instrument.
2. Specify endogenous regressors, included exogenous covariates and excluded instruments; inspect rank and first-stage variation.
3. Estimate reduced form and first stage before 2SLS, LIML or supported GMM and record instrument count.
4. Use diagnostics and weak-instrument-robust inference appropriate to the error structure when available; retain wide or unbounded sets.
5. Challenge exclusion and monotonicity where relevant, compare plausible instrument sets and report the resulting estimand.

## Checks and failure handling

- A first-stage threshold or overidentification p-value does not prove instrument validity. Do not substitute conventional Wald intervals for weak-identification-robust inference.
- Run a tiny supported case before scale-up, preserve all failed and unfavorable outcomes, and diagnose discrepancies within a finite budget. Read the source coverage notes before inferring implementation support.
- Keep observations, causal assumptions, simulated predictions and normative welfare choices separately labeled. Examine subgroup losses and access burdens even when aggregate outcomes improve.

## Deliverable

An IV evidence ledger with first stage, reduced form, assumptions and uncertainty. Include actual execution and evidence status, artifact identities, distributional implications, unresolved alternatives and the next discriminating action.

## Resources

- [Exact task source excerpts](references/source-excerpts.json)
- [Task source reading guide](references/source-notes.md)
- [Economic study record](templates/study-record.json)
- [Policy options record](templates/policy-options.json)
