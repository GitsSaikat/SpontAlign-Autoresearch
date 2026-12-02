---
name: sa-ss-design-social-agent-models
description: "Use when you need to turn a social explanation into a testable agent-based model."
---

# Design agent-based social mechanism models

## Inputs and scope

Start from the researcher’s question and available project materials. Recover the population, unit, prior decisions, authorized resources and relevant evidence. Infer routine defaults and record them; ask only for indispensable missing intent or access. Read [the scientific contract](references/ss-scientific-contract.md) and [shared execution contract](references/research-contract.md).

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Specify agents, institutions, interactions, state variables and the macro pattern to explain.
2. Write competing behavioral rules capable of generating different observable predictions.
3. Implement the smallest documented Mesa model with explicit activation order and state transitions.
4. Verify tiny cases and conservation/accounting invariants before running a parameter study.
5. Compare generated micro and macro patterns with external observations and retain rival rules with similar fits.

## Checks and failure handling

- A model that reproduces one macro pattern does not uniquely identify its behavioral mechanism.
- Preserve original observations, rejected explanations and all completed outcomes. Diagnose discrepancies within the declared budget and record changes to the question, measurement or assumptions.
- Verify the selected documented operation on a small case before scale-up. Keep simulated, source-inspected, structurally checked and actually executed evidence separately labeled.

## Deliverable

A mechanism specification, executable small model and discriminating validation plan. Include the evidence status, source/analysis identities, decision record and next discriminating action.

## Resources

- [Exact task source excerpts](references/source-excerpts.json)
- [Source reading guide](references/source-notes.md)
- [Scientific study record](templates/study-record.json)
