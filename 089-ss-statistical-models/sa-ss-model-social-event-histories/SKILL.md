---
name: sa-ss-model-social-event-histories
description: "Use when you need to study time to social events with explicit risk sets."
---

# Model social event histories

## Inputs and scope

Start from the researcher’s question and available project materials. Recover the population, unit, prior decisions, authorized resources and relevant evidence. Infer routine defaults and record them; ask only for indispensable missing intent or access. Read [the scientific contract](references/ss-scientific-contract.md) and [shared execution contract](references/research-contract.md).

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Define time origin, entry, event, observation end and time-varying exposure.
2. Construct event histories and risk sets without using information from the future.
3. Fit documented survival curves or Cox/event-history models suited to the data.
4. Check proportional hazards, event coding, repeated-event dependence and influential cases.
5. Interpret hazards separately from cumulative risks and specify how competing events enter the target.

## Checks and failure handling

- Immortal time, delayed entry and informative observation can change the estimand; preserve event and observation timelines.
- Preserve original observations, rejected explanations and all completed outcomes. Diagnose discrepancies within the declared budget and record changes to the question, measurement or assumptions.
- Verify the selected documented operation on a small case before scale-up. Keep simulated, source-inspected, structurally checked and actually executed evidence separately labeled.

## Deliverable

An event-history dataset contract, fitted model, diagnostic evidence and time-specific interpretation. Include the evidence status, source/analysis identities, decision record and next discriminating action.

## Resources

- [Exact task source excerpts](references/source-excerpts.json)
- [Source reading guide](references/source-notes.md)
- [Scientific study record](templates/study-record.json)
