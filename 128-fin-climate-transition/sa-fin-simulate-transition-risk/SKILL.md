---
name: sa-fin-simulate-transition-risk
description: "Use when you need to study conditional transition losses and financial feedback."
---

# Simulate financial transition risk

## Inputs and scope

Start from the financial question, institutional setting, affected people, available data/code and prior decisions. Infer routine defaults and record assumptions; ask only for indispensable intent, access or authorization. Read [the finance scientific contract](references/fin-scientific-contract.md), [shared execution contract](references/research-contract.md) and [method decision card](references/method-decision-card.md). Define the scientific or institutional decision this study could change.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Define scenario vintage, narrative, carbon/energy/macro paths and baseline.
2. Specify transmission to revenues, costs, default, prices and balance sheets with calibrated/assumed parameters labeled.
3. Run a tiny accounting-consistent scenario and verify no-shock behavior.
4. Stress adaptation, financing, portfolio adjustment and feedback assumptions.
5. Report conditional losses, resilience and policy tradeoffs without treating scenarios as forecasts or assigned probabilities.

## Checks and failure handling

- A downloaded narrative is not sufficient to implement a quantitative scenario. Missing scenario data or damaged PDF equations must be resolved first.
- Verify a tiny supported case before scale-up. Diagnose discrepancies within declared time/cost/candidate caps and at most two diagnosed retries for a new configuration. Preserve failed, adverse and inconclusive outcomes and record amendments.
- Separate measurements, causal assumptions, conditional model predictions and normative judgments. Examine effects on affected people, essential services and public risk even when private returns improve.

## Deliverable

A conditional transition simulation with verified mappings and sensitivity. Record actual commands, versions, resources, evidence level, artifact identities, unresolved alternatives and the next discriminating action.

## Resources

- [Exact task source excerpts](references/source-excerpts.json)
- [Task source reading guide](references/source-notes.md)
- [Financial study record](templates/study-record.json)
- [Institutional policy options record](templates/policy-options.json)
