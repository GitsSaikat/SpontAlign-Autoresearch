---
name: sa-fin-audit-backtest-leakage
description: "Use when you need to detect future information and selection artifacts in financial backtests."
---

# Audit backtest leakage

## Inputs and scope

Start from the financial question, institutional setting, affected people, available data/code and prior decisions. Infer routine defaults and record assumptions; ask only for indispensable intent, access or authorization. Read [the finance scientific contract](references/fin-scientific-contract.md), [shared execution contract](references/research-contract.md) and [method decision card](references/method-decision-card.md). Define the scientific or institutional decision this study could change.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Trace each signal to raw inputs and their true availability times.
2. Inspect same-bar fills, revised fundamentals, current constituents, global scaling and outcome-overlap leakage.
3. Check as-of joins, filing amendments, venue calendars and data alignment manually on small examples.
4. Rerun the fixed candidate with corrected timing and selection on matched samples.
5. Report the portion of apparent performance explained by contamination and preserve the original failed result.

## Checks and failure handling

- Time-sorted rows alone do not establish a valid historical information set. A new random split cannot undo an inspected holdout.
- Verify a tiny supported case before scale-up. Diagnose discrepancies within declared time/cost/candidate caps and at most two diagnosed retries for a new configuration. Preserve failed, adverse and inconclusive outcomes and record amendments.
- Separate measurements, causal assumptions, conditional model predictions and normative judgments. Examine effects on affected people, essential services and public risk even when private returns improve.

## Deliverable

A leakage finding log and corrected exploratory comparison. Record actual commands, versions, resources, evidence level, artifact identities, unresolved alternatives and the next discriminating action.

## Resources

- [Exact task source excerpts](references/source-excerpts.json)
- [Task source reading guide](references/source-notes.md)
- [Financial study record](templates/study-record.json)
- [Institutional policy options record](templates/policy-options.json)
