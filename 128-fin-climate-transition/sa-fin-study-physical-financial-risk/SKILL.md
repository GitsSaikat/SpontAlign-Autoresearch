---
name: sa-fin-study-physical-financial-risk
description: "Use when you need to evaluate financial consequences of physical hazards."
---

# Study physical financial risk

## Inputs and scope

Start from the financial question, institutional setting, affected people, available data/code and prior decisions. Infer routine defaults and record assumptions; ask only for indispensable intent, access or authorization. Read [the finance scientific contract](references/fin-scientific-contract.md), [shared execution contract](references/research-contract.md) and [method decision card](references/method-decision-card.md). Define the scientific or institutional decision this study could change.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Define hazard, event frequency/intensity, exposure, vulnerability and insurance/credit channels.
2. Inspect provenance and spatial/temporal resolution of required hazard and asset inputs.
3. Use a supplied, explicitly defined loss model with documented hazard, exposure, vulnerability and aggregation inputs; otherwise analyze the provided exposure records and conditional assumptions.
4. Propagate exposure, vulnerability, tail and adaptation uncertainty and compare independently observed events where possible.
5. Report uninsured/household burdens, access and institutional solvency separately.

## Checks and failure handling

- Generic actuarial software does not establish a validated climate-hazard model. Historical event data may not represent a changing climate.
- Verify a tiny supported case before scale-up. Diagnose discrepancies within declared time/cost/candidate caps and at most two diagnosed retries for a new configuration. Preserve failed, adverse and inconclusive outcomes and record amendments.
- Separate measurements, causal assumptions, conditional model predictions and normative judgments. Examine effects on affected people, essential services and public risk even when private returns improve.

## Deliverable

An exposure audit or conditional loss study with explicit inputs and assumptions. Record actual commands, versions, resources, evidence level, artifact identities, unresolved alternatives and the next discriminating action.

## Resources

- [Exact task source excerpts](references/source-excerpts.json)
- [Task source reading guide](references/source-notes.md)
- [Financial study record](templates/study-record.json)
- [Institutional policy options record](templates/policy-options.json)
