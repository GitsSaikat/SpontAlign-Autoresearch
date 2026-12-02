---
name: sa-fin-construct-claims-triangles
description: "Use when you need to prepare insurance loss data with consistent exposure and valuation dates."
---

# Construct claims triangles

## Inputs and scope

Start from the financial question, institutional setting, affected people, available data/code and prior decisions. Infer routine defaults and record assumptions; ask only for indispensable intent, access or authorization. Read [the finance scientific contract](references/fin-scientific-contract.md), [shared execution contract](references/research-contract.md) and [method decision card](references/method-decision-card.md). Define the scientific or institutional decision this study could change.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Define origin, development and valuation periods, currency, paid/incurred basis and exposure.
2. Construct cumulative and incremental triangles with explicit missing/unobserved cells.
3. Audit claims coding, recoveries, inflation, portfolio changes and data revisions.
4. Reconcile triangle totals with a small underlying claims ledger and accounting snapshots.
5. Freeze valuation-date cohorts before fitting development models.

## Checks and failure handling

- A future unobserved cell is not a realized zero. Mixing paid/incurred or valuation bases can invalidate development patterns.
- Verify a tiny supported case before scale-up. Diagnose discrepancies within declared time/cost/candidate caps and at most two diagnosed retries for a new configuration. Preserve failed, adverse and inconclusive outcomes and record amendments.
- Separate measurements, causal assumptions, conditional model predictions and normative judgments. Examine effects on affected people, essential services and public risk even when private returns improve.

## Deliverable

An accounting-reconciled triangle and exposure data contract. Record actual commands, versions, resources, evidence level, artifact identities, unresolved alternatives and the next discriminating action.

## Resources

- [Exact task source excerpts](references/source-excerpts.json)
- [Task source reading guide](references/source-notes.md)
- [Financial study record](templates/study-record.json)
- [Institutional policy options record](templates/policy-options.json)
