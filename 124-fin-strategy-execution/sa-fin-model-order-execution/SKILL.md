---
name: sa-fin-model-order-execution
description: "Use when you need to study execution assumptions with latency, queue and liquidity sensitivity."
---

# Model order execution

## Inputs and scope

Start from the financial question, institutional setting, affected people, available data/code and prior decisions. Infer routine defaults and record assumptions; ask only for indispensable intent, access or authorization. Read [the finance scientific contract](references/fin-scientific-contract.md), [shared execution contract](references/research-contract.md) and [method decision card](references/method-decision-card.md). Define the scientific or institutional decision this study could change.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Define venue rules, order types, data resolution, timestamps and execution objective.
2. Select supported latency, queue, partial-fill and fee models and record their calibration evidence.
3. Verify a tiny order-book or bar replay against a hand-checked event sequence.
4. Stress uncertain queue position, stale quotes, liquidity and adverse selection.
5. Compare fills and costs against independent execution evidence where available and bound capacity claims.

## Checks and failure handling

- Market replay generally does not model the full counterfactual market impact of submitted orders. A favorable queue assumption is not fill evidence.
- Verify a tiny supported case before scale-up. Diagnose discrepancies within declared time/cost/candidate caps and at most two diagnosed retries for a new configuration. Preserve failed, adverse and inconclusive outcomes and record amendments.
- Separate measurements, causal assumptions, conditional model predictions and normative judgments. Examine effects on affected people, essential services and public risk even when private returns improve.

## Deliverable

An execution-model contract and sensitivity/validation study. Record actual commands, versions, resources, evidence level, artifact identities, unresolved alternatives and the next discriminating action.

## Resources

- [Exact task source excerpts](references/source-excerpts.json)
- [Task source reading guide](references/source-notes.md)
- [Financial study record](templates/study-record.json)
- [Institutional policy options record](templates/policy-options.json)
