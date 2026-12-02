---
name: sa-fin-optimize-financial-portfolios
description: "Use when you need to solve portfolio allocations with verified objectives and feasible constraints."
---

# Optimize constrained financial portfolios

## Inputs and scope

Start from the financial question, institutional setting, affected people, available data/code and prior decisions. Infer routine defaults and record assumptions; ask only for indispensable intent, access or authorization. Read [the finance scientific contract](references/fin-scientific-contract.md), [shared execution contract](references/research-contract.md) and [method decision card](references/method-decision-card.md). Define the scientific or institutional decision this study could change.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Specify expected-return/risk inputs, weights, budget, leverage, liquidity and concentration constraints.
2. Select a supported formulation and available solver; check convexity or disclose nonconvex structure.
3. Verify a tiny allocation by hand and inspect solver status, residuals and binding constraints.
4. Include transaction/holding costs and compare simple feasible baselines on common data.
5. Stress input perturbations and report allocation stability, feasibility and out-of-sample outcomes.

## Checks and failure handling

- A solver solution is conditional on input estimates. Local solutions and mixed-integer gaps must not be described as proved global optima.
- Verify a tiny supported case before scale-up. Diagnose discrepancies within declared time/cost/candidate caps and at most two diagnosed retries for a new configuration. Preserve failed, adverse and inconclusive outcomes and record amendments.
- Separate measurements, causal assumptions, conditional model predictions and normative judgments. Examine effects on affected people, essential services and public risk even when private returns improve.

## Deliverable

An allocation certificate and benchmarked sensitivity study. Record actual commands, versions, resources, evidence level, artifact identities, unresolved alternatives and the next discriminating action.

## Resources

- [Exact task source excerpts](references/source-excerpts.json)
- [Task source reading guide](references/source-notes.md)
- [Financial study record](templates/study-record.json)
- [Institutional policy options record](templates/policy-options.json)
