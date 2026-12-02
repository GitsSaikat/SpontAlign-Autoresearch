---
name: sa-fin-define-credit-outcomes
description: "Use when you need to specify credit-risk and consumer-outcome targets."
---

# Define credit outcomes

## Inputs and scope

Start from the financial question, institutional setting, affected people, available data/code and prior decisions. Infer routine defaults and record assumptions; ask only for indispensable intent, access or authorization. Read [the finance scientific contract](references/fin-scientific-contract.md), [shared execution contract](references/research-contract.md) and [method decision card](references/method-decision-card.md). Define the scientific or institutional decision this study could change.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Define borrower/exposure units, default/delinquency events, horizon and observation/performance windows.
2. Distinguish PD, loss given default, exposure at default, prepayment and realized loss.
3. Record censoring, restructurings, cures, recoveries and eligibility/approval selection.
4. Include affordability, fees, debt burden and access outcomes when studying institutional performance.
5. Check labels and timing against independent cases before any model fitting.

## Checks and failure handling

- A lender loss target and borrower welfare are different outcomes. Labels observed only for approved applicants are selected.
- Verify a tiny supported case before scale-up. Diagnose discrepancies within declared time/cost/candidate caps and at most two diagnosed retries for a new configuration. Preserve failed, adverse and inconclusive outcomes and record amendments.
- Separate measurements, causal assumptions, conditional model predictions and normative judgments. Examine effects on affected people, essential services and public risk even when private returns improve.

## Deliverable

A credit outcome and sampling contract with verified labels. Record actual commands, versions, resources, evidence level, artifact identities, unresolved alternatives and the next discriminating action.

## Resources

- [Exact task source excerpts](references/source-excerpts.json)
- [Task source reading guide](references/source-notes.md)
- [Financial study record](templates/study-record.json)
- [Institutional policy options record](templates/policy-options.json)
