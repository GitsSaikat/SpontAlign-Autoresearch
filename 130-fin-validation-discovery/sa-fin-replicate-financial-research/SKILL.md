---
name: sa-fin-replicate-financial-research
description: "Use when you need to reproduce finance findings and explain data or implementation discrepancies."
---

# Replicate financial research

## Inputs and scope

Start from the financial question, institutional setting, affected people, available data/code and prior decisions. Infer routine defaults and record assumptions; ask only for indispensable intent, access or authorization. Read [the finance scientific contract](references/fin-scientific-contract.md), [shared execution contract](references/research-contract.md) and [method decision card](references/method-decision-card.md). Define the scientific or institutional decision this study could change.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Recover original versions, data rights, cohorts, conventions, code and target results.
2. Replay documented calculations with actual commands and preserved raw outputs.
3. Reconcile date alignment, dropped rows, factor revisions, costs, covariance and numerical defaults.
4. Independently recalculate key quantities on tiny subsets and compare appropriate second implementations.
5. Classify discrepancies and retain every failed or inconclusive reproduction attempt.

## Checks and failure handling

- A recreation using revised data answers a different replication question from an exact vintage reproduction.
- Verify a tiny supported case before scale-up. Diagnose discrepancies within declared time/cost/candidate caps and at most two diagnosed retries for a new configuration. Preserve failed, adverse and inconclusive outcomes and record amendments.
- Separate measurements, causal assumptions, conditional model predictions and normative judgments. Examine effects on affected people, essential services and public risk even when private returns improve.

## Deliverable

A replication dossier with data/code identities and discrepancy attribution. Record actual commands, versions, resources, evidence level, artifact identities, unresolved alternatives and the next discriminating action.

## Resources

- [Exact task source excerpts](references/source-excerpts.json)
- [Task source reading guide](references/source-notes.md)
- [Financial study record](templates/study-record.json)
- [Institutional policy options record](templates/policy-options.json)
