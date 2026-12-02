---
name: sa-fin-build-point-in-time-panels
description: "Use when you need to construct financial panels using information available at each decision."
---

# Build point-in-time financial panels

## Inputs and scope

Start from the financial question, institutional setting, affected people, available data/code and prior decisions. Infer routine defaults and record assumptions; ask only for indispensable intent, access or authorization. Read [the finance scientific contract](references/fin-scientific-contract.md), [shared execution contract](references/research-contract.md) and [method decision card](references/method-decision-card.md). Define the scientific or institutional decision this study could change.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Distinguish observation, publication, acceptance, amendment, availability, decision and execution timestamps.
2. Build as-of joins with documented publication lags, restatement policy and timezones.
3. Keep fiscal periods and filing availability separate and check several amended filings manually.
4. Construct entity/security panels with stable identifiers and explicit listing, delisting, entry and exit.
5. Fit transformations within development folds and freeze origin-specific information sets before evaluation.

## Checks and failure handling

- Restated accounts and current ticker mappings can leak future knowledge. A fiscal year-end date is not a public filing date.
- Verify a tiny supported case before scale-up. Diagnose discrepancies within declared time/cost/candidate caps and at most two diagnosed retries for a new configuration. Preserve failed, adverse and inconclusive outcomes and record amendments.
- Separate measurements, causal assumptions, conditional model predictions and normative judgments. Examine effects on affected people, essential services and public risk even when private returns improve.

## Deliverable

A point-in-time panel contract and information-availability audit. Record actual commands, versions, resources, evidence level, artifact identities, unresolved alternatives and the next discriminating action.

## Resources

- [Exact task source excerpts](references/source-excerpts.json)
- [Task source reading guide](references/source-notes.md)
- [Financial study record](templates/study-record.json)
- [Institutional policy options record](templates/policy-options.json)
