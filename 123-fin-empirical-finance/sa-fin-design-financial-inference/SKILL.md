---
name: sa-fin-design-financial-inference
description: "Use when you need to align finance uncertainty with dependence and researcher selection."
---

# Design financial inference

## Inputs and scope

Start from the financial question, institutional setting, affected people, available data/code and prior decisions. Infer routine defaults and record assumptions; ask only for indispensable intent, access or authorization. Read [the finance scientific contract](references/fin-scientific-contract.md), [shared execution contract](references/research-contract.md) and [method decision card](references/method-decision-card.md). Define the scientific or institutional decision this study could change.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Identify independent units, common shocks, repeated entities and overlapping outcome windows.
2. Choose documented HAC, clustered, block-bootstrap or design-specific inference appropriate to those dependencies.
3. Record sample/cluster counts, bandwidths, resampling blocks and small-sample corrections.
4. Account for the full candidate and specification search, including discarded outcomes and hyperparameters.
5. Check a small synthetic design and state what low power, weak identification or few independent units leaves unresolved.

## Checks and failure handling

- Thousands of overlapping trades are not thousands of independent observations. Multiplicity correction cannot repair invalid identification.
- Verify a tiny supported case before scale-up. Diagnose discrepancies within declared time/cost/candidate caps and at most two diagnosed retries for a new configuration. Preserve failed, adverse and inconclusive outcomes and record amendments.
- Separate measurements, causal assumptions, conditional model predictions and normative judgments. Examine effects on affected people, essential services and public risk even when private returns improve.

## Deliverable

An inference contract and selection-aware uncertainty analysis. Record actual commands, versions, resources, evidence level, artifact identities, unresolved alternatives and the next discriminating action.

## Resources

- [Exact task source excerpts](references/source-excerpts.json)
- [Task source reading guide](references/source-notes.md)
- [Financial study record](templates/study-record.json)
- [Institutional policy options record](templates/policy-options.json)
