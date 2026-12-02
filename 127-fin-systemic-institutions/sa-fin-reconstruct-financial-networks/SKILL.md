---
name: sa-fin-reconstruct-financial-networks
description: "Use when you need to build financial exposure networks with accountable uncertainty."
---

# Reconstruct financial networks

## Inputs and scope

Start from the financial question, institutional setting, affected people, available data/code and prior decisions. Infer routine defaults and record assumptions; ask only for indispensable intent, access or authorization. Read [the finance scientific contract](references/fin-scientific-contract.md), [shared execution contract](references/research-contract.md) and [method decision card](references/method-decision-card.md). Define the scientific or institutional decision this study could change.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Define nodes, directed exposure types, units, dates, netting and consolidation boundaries.
2. Preserve observed links and distinguish inferred/missing exposures from zeros.
3. Reconcile bilateral exposures with balance-sheet totals and record reconstruction assumptions.
4. Compare plausible network reconstructions with uncertainty rather than selecting one convenient topology.
5. Assess which systemic conclusions depend on unobserved links or concentration.

## Checks and failure handling

- Network centrality is not itself a measure of causal contagion loss. Inferred links require independent evidence or sensitivity.
- Verify a tiny supported case before scale-up. Diagnose discrepancies within declared time/cost/candidate caps and at most two diagnosed retries for a new configuration. Preserve failed, adverse and inconclusive outcomes and record amendments.
- Separate measurements, causal assumptions, conditional model predictions and normative judgments. Examine effects on affected people, essential services and public risk even when private returns improve.

## Deliverable

An exposure graph, accounting checks and reconstruction uncertainty record. Record actual commands, versions, resources, evidence level, artifact identities, unresolved alternatives and the next discriminating action.

## Resources

- [Exact task source excerpts](references/source-excerpts.json)
- [Task source reading guide](references/source-notes.md)
- [Financial study record](templates/study-record.json)
- [Institutional policy options record](templates/policy-options.json)
