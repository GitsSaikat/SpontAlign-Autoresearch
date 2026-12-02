---
name: sa-econ-evaluate-cutoff-policies
description: "Use when you need to estimate local policy effects at eligibility thresholds."
---

# Evaluate cutoff-based policies

## Inputs and scope

Start from the economic question, available data/code, institutions and prior decisions. Infer routine defaults and record them. Ask only for indispensable intent, access or authorization. Read [the economics scientific contract](references/econ-scientific-contract.md) and [shared execution contract](references/research-contract.md). Define affected people and the decision that this study could change.

Read [the method decision card](references/method-decision-card.md) before choosing the design, estimand or computational method.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Explain the eligibility rule, running variable, cutoff, compliance and continuity or local-randomization estimand.
2. Check score discreteness, sorting, missingness, concurrent thresholds and predetermined covariate behavior.
3. Choose supported local-polynomial or local-randomization inference; specify fuzzy compliance when needed.
4. Report bandwidth, effective sample, bias-correction and uncertainty conventions, plus justified sensitivity windows.
5. Distinguish a local cutoff effect from population effects and document threats that diagnostic tests cannot resolve.

## Checks and failure handling

- Density-test non-rejection does not prove no manipulation. High-order global polynomials are not a substitute for a justified local design.
- Run a tiny supported case before scale-up, preserve all failed and unfavorable outcomes, and diagnose discrepancies within a finite budget. Read the source coverage notes before inferring implementation support.
- Keep observations, causal assumptions, simulated predictions and normative welfare choices separately labeled. Examine subgroup losses and access burdens even when aggregate outcomes improve.

## Deliverable

An RD design dossier with local effect, support and identification checks. Include actual execution and evidence status, artifact identities, distributional implications, unresolved alternatives and the next discriminating action.

## Resources

- [Exact task source excerpts](references/source-excerpts.json)
- [Task source reading guide](references/source-notes.md)
- [Economic study record](templates/study-record.json)
- [Policy options record](templates/policy-options.json)
