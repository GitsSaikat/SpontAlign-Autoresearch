---
name: sa-econ-estimate-synthetic-policy-controls
description: "Use when you need to evaluate aggregate interventions with credible donor comparisons."
---

# Estimate synthetic policy controls

## Inputs and scope

Start from the economic question, available data/code, institutions and prior decisions. Infer routine defaults and record them. Ask only for indispensable intent, access or authorization. Read [the economics scientific contract](references/econ-scientific-contract.md) and [shared execution contract](references/research-contract.md). Define affected people and the decision that this study could change.

Read [the method decision card](references/method-decision-card.md) before choosing the design, estimand or computational method.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Define treated units, intervention timing, donor eligibility and balanced pre/post panel requirements.
2. Audit donor contamination, spillovers, anticipation and pre-period fit; separate donor selection from outcome confirmation.
3. Estimate the supported synthetic DiD design and inspect unit/time weights and effective support.
4. Use placebo, bootstrap or other supported inference matched to the treatment structure and donor assumptions.
5. Challenge the result with leave-one-donor-out analyses, alternate preperiods and prespecified outcome placebos.

## Checks and failure handling

- A good preperiod fit cannot establish untreated postperiod comparability. Verify software support before using multiple staggered treatment structures.
- Run a tiny supported case before scale-up, preserve all failed and unfavorable outcomes, and diagnose discrepancies within a finite budget. Read the source coverage notes before inferring implementation support.
- Keep observations, causal assumptions, simulated predictions and normative welfare choices separately labeled. Examine subgroup losses and access burdens even when aggregate outcomes improve.

## Deliverable

A donor and weight audit, counterfactual path and uncertainty record. Include actual execution and evidence status, artifact identities, distributional implications, unresolved alternatives and the next discriminating action.

## Resources

- [Exact task source excerpts](references/source-excerpts.json)
- [Task source reading guide](references/source-notes.md)
- [Economic study record](templates/study-record.json)
- [Policy options record](templates/policy-options.json)
