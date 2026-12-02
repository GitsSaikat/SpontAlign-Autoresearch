---
name: sa-qec-form-mechanistic-hypotheses
description: "Use when you need to turn a QEC observation into falsifiable explanations and efficient discriminating studies."
---

# Form mechanistic QEC hypotheses

## Inputs and scope

Observed behavior or topic, code/noise/decoder conditions, available measurements, and budget. Read [the QEC scientific contract](references/qec-scientific-contract.md) and [shared research contract](references/research-contract.md). Recover existing choices and infer ordinary defaults; ask only for indispensable scientific intent, access, or consequential authorization.

Select the documented operations and supplied mathematical foundations needed for this task. Complete the supported subproblem before extending the study.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Separate empirical facts from assumptions about degeneracy, correlations, locality, scheduling, or decoder capacity.
2. Generate explanations including altered distance, changed gate counts, different decoder priors, and selection artifacts.
3. Predict how each explanation responds to controlled changes in fault locations, bias, schedule, or decoder information.
4. Specify a minimal contrast and the strongest plausible counterexample to the preferred explanation.
5. Rank studies by expected discrimination, feasibility, and cost without inventing probabilities or novelty.

## Checks and failure handling

- A lower logical error rate alone does not identify why it changed.
- Match both the fault distribution and information visible to decoders when testing a mechanism.
- Preserve failed invariants and counterexamples. Diagnose the smallest suspect case within the retry budget; do not use invalid or missing outputs to support a claim.

## Deliverable

Hypothesis/control table, predicted outcomes, counterexamples, and prioritized study. Separate actual measurements/proofs, exploratory interpretation, and proposed work. State remaining uncertainty and the next scientific decision.

## Resources

- [Source reading guide](references/source-notes.md)
- [Task-local source excerpts](references/source-excerpts.json)
- [Scientific study record](templates/study-record.json)
