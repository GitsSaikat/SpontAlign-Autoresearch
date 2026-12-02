---
name: sa-fin-verify-financial-reference-cases
description: "Use when you need to check finance calculations against independent identities and tiny cases."
---

# Verify financial reference cases

## Inputs and scope

Start from the financial question, institutional setting, affected people, available data/code and prior decisions. Infer routine defaults and record assumptions; ask only for indispensable intent, access or authorization. Read [the finance scientific contract](references/fin-scientific-contract.md), [shared execution contract](references/research-contract.md) and [method decision card](references/method-decision-card.md). Define the scientific or institutional decision this study could change.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Define the calculation, units, conventions and acceptance tolerance before testing.
2. Construct hand-computable pricing, cash-flow, return or exposure fixtures.
3. Check applicable identities, bounds, probability mass and accounting conservation.
4. Compare independent formulations and disclose shared model/backend dependencies.
5. Trace discrepancies to the first convention, numerical or transformation mismatch and rerun affected downstream work.

## Checks and failure handling

- An accounting or pricing identity verifies a conditional calculation, not behavioral realism or social benefit.
- Verify a tiny supported case before scale-up. Diagnose discrepancies within declared time/cost/candidate caps and at most two diagnosed retries for a new configuration. Preserve failed, adverse and inconclusive outcomes and record amendments.
- Separate measurements, causal assumptions, conditional model predictions and normative judgments. Examine effects on affected people, essential services and public risk even when private returns improve.

## Deliverable

A replayable reference-case record and resolved or bounded discrepancies. Record actual commands, versions, resources, evidence level, artifact identities, unresolved alternatives and the next discriminating action.

## Resources

- [Exact task source excerpts](references/source-excerpts.json)
- [Task source reading guide](references/source-notes.md)
- [Financial study record](templates/study-record.json)
- [Institutional policy options record](templates/policy-options.json)
