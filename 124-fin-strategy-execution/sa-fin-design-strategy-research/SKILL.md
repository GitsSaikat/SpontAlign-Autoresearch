---
name: sa-fin-design-strategy-research
description: "Use when you need to test a proposed financial mechanism without overfitting a strategy search."
---

# Design financial strategy research

## Inputs and scope

Start from the financial question, institutional setting, affected people, available data/code and prior decisions. Infer routine defaults and record assumptions; ask only for indispensable intent, access or authorization. Read [the finance scientific contract](references/fin-scientific-contract.md), [shared execution contract](references/research-contract.md) and [method decision card](references/method-decision-card.md). Define the scientific or institutional decision this study could change.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. State the proposed mechanism, tradable information, expected behavior and conditions that would refute it.
2. Freeze universe, candidate family, benchmark, risk budget, costs and decision/execution timing.
3. Split time and linked entities so tuning cannot inspect final outcomes or overlapping labels.
4. Run one transparent baseline and a bounded candidate search, retaining every trial.
5. Confirm the selected hypothesis on appropriate independent data and distinguish forecasting from deployable net performance.

## Checks and failure handling

- A parameter sweep is exploratory discovery; selecting its maximum does not produce a confirmed return estimate.
- Verify a tiny supported case before scale-up. Diagnose discrepancies within declared time/cost/candidate caps and at most two diagnosed retries for a new configuration. Preserve failed, adverse and inconclusive outcomes and record amendments.
- Separate measurements, causal assumptions, conditional model predictions and normative judgments. Examine effects on affected people, essential services and public risk even when private returns improve.

## Deliverable

A bounded strategy protocol and full candidate ledger. Record actual commands, versions, resources, evidence level, artifact identities, unresolved alternatives and the next discriminating action.

## Resources

- [Exact task source excerpts](references/source-excerpts.json)
- [Task source reading guide](references/source-notes.md)
- [Financial study record](templates/study-record.json)
- [Institutional policy options record](templates/policy-options.json)
