---
name: sa-fin-evaluate-allocation-robustness
description: "Use when you need to test whether portfolio choices survive uncertainty and objective changes."
---

# Evaluate allocation robustness

## Inputs and scope

Start from the financial question, institutional setting, affected people, available data/code and prior decisions. Infer routine defaults and record assumptions; ask only for indispensable intent, access or authorization. Read [the finance scientific contract](references/fin-scientific-contract.md), [shared execution contract](references/research-contract.md) and [method decision card](references/method-decision-card.md). Define the scientific or institutional decision this study could change.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Freeze candidate allocations, information sets, objectives and evaluation horizons.
2. Compare estimation windows, risk measures and prespecified scenario families without retuning on the final holdout.
3. Report worst periods, downside outcomes, concentration and feasibility alongside averages.
4. Distinguish sampling, parameter, model and normative-objective uncertainty.
5. Identify stable choices, ranking reversals and the additional evidence that would change the allocation.

## Checks and failure handling

- A robust-optimization result protects against the declared uncertainty set, not every plausible future.
- Verify a tiny supported case before scale-up. Diagnose discrepancies within declared time/cost/candidate caps and at most two diagnosed retries for a new configuration. Preserve failed, adverse and inconclusive outcomes and record amendments.
- Separate measurements, causal assumptions, conditional model predictions and normative judgments. Examine effects on affected people, essential services and public risk even when private returns improve.

## Deliverable

An allocation stability frontier and evidence-linked decision rule. Record actual commands, versions, resources, evidence level, artifact identities, unresolved alternatives and the next discriminating action.

## Resources

- [Exact task source excerpts](references/source-excerpts.json)
- [Task source reading guide](references/source-notes.md)
- [Financial study record](templates/study-record.json)
- [Institutional policy options record](templates/policy-options.json)
