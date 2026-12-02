---
name: sa-ss-challenge-causal-assumptions
description: "Use when you need to test how social causal conclusions depend on unverifiable assumptions."
---

# Challenge causal assumptions and robustness

## Inputs and scope

Start from the researcher’s question and available project materials. Recover the population, unit, prior decisions, authorized resources and relevant evidence. Infer routine defaults and record them; ask only for indispensable missing intent or access. Read [the scientific contract](references/ss-scientific-contract.md) and [shared execution contract](references/research-contract.md).

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Identify the assumption most capable of reversing the substantive conclusion.
2. Match omitted-variable, trend-deviation or graph-refutation tools to the original estimator.
3. Set sensitivity parameters and benchmarks from subject knowledge and observed covariates before seeking favorable thresholds.
4. Compute effect and interval changes over the full declared range.
5. Report the smallest meaningful violation that changes the decision and design a follow-up observation addressing it.

## Checks and failure handling

- Check the scale and meaning of every sensitivity parameter; apply HonestDiD to compatible event-study objects and sensemakr to its documented regression scope.
- Preserve original observations, rejected explanations and all completed outcomes. Diagnose discrepancies within the declared budget and record changes to the question, measurement or assumptions.
- Verify the selected documented operation on a small case before scale-up. Keep simulated, source-inspected, structurally checked and actually executed evidence separately labeled.

## Deliverable

A sensitivity surface, benchmark rationale, conclusion-changing thresholds and a targeted next study. Include the evidence status, source/analysis identities, decision record and next discriminating action.

## Resources

- [Exact task source excerpts](references/source-excerpts.json)
- [Source reading guide](references/source-notes.md)
- [Scientific study record](templates/study-record.json)
