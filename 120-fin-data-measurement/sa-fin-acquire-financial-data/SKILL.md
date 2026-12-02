---
name: sa-fin-acquire-financial-data
description: "Use when you need to retrieve financial data with auditable definitions and source identities."
---

# Acquire documented financial data

## Inputs and scope

Start from the financial question, institutional setting, affected people, available data/code and prior decisions. Infer routine defaults and record assumptions; ask only for indispensable intent, access or authorization. Read [the finance scientific contract](references/fin-scientific-contract.md), [shared execution contract](references/research-contract.md) and [method decision card](references/method-decision-card.md). Define the scientific or institutional decision this study could change.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Define security/entity universe, venue, instruments, dates, frequency, field meanings and research rights.
2. Inspect query interfaces and metadata; preserve exact queries, source versions, raw responses and retrieval times.
3. Validate identifiers, currencies, units, missing/flagged observations and corporate-action treatment on tiny cases.
4. Audit join cardinalities, sample coverage and licensing before constructing the research cohort.
5. Freeze the retrieved snapshots, field definitions and reproducible extraction plan.

## Checks and failure handling

- Select concrete operations from the retained WRDS, edgartools, SDMX and BIS definitions; match each query to its documented interface and data rights.
- Verify a tiny supported case before scale-up. Diagnose discrepancies within declared time/cost/candidate caps and at most two diagnosed retries for a new configuration. Preserve failed, adverse and inconclusive outcomes and record amendments.
- Separate measurements, causal assumptions, conditional model predictions and normative judgments. Examine effects on affected people, essential services and public risk even when private returns improve.

## Deliverable

An immutable data snapshot, query ledger and coverage audit. Record actual commands, versions, resources, evidence level, artifact identities, unresolved alternatives and the next discriminating action.

## Resources

- [Exact task source excerpts](references/source-excerpts.json)
- [Task source reading guide](references/source-notes.md)
- [Financial study record](templates/study-record.json)
- [Institutional policy options record](templates/policy-options.json)
