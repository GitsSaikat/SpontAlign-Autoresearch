---
name: sa-dgv-analyze-private-statistics
description: "Use when you need to compute statistics and models with explicit privacy parameters."
---

# Analyze data with private statistics

## Inputs and scope

Start from the research question and available data, code and prior decisions. Recover intended use, units, source identities and authorized resources. Infer routine defaults and record them; ask only for indispensable missing intent or access. Read [the scientific contract](references/dgv-scientific-contract.md) and [shared execution contract](references/research-contract.md).

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Define the query, protected unit, neighboring relation and public bounds.
2. Select documented mechanisms or estimators with verified sensitivity/bound conventions.
3. Allocate a privacy budget across queries, fits and releases.
4. Check a small supported execution and record actual accountant state and clipping choices.
5. Compare private and nonprivate estimates on authorized evaluation data with uncertainty and utility effects separated.

## Checks and failure handling

- Privately estimating data-dependent bounds also consumes budget unless justified as public or handled by a valid mechanism.
- Preserve original observations, rejected hypotheses, failed candidates and inconclusive results. Diagnose discrepancies within the declared budget and record every scientific or procedural amendment.
- Verify selected documented operations on a tiny case before scale-up. Distinguish source inspection, structural checks, synthetic tests, API execution and independent empirical confirmation.

## Deliverable

A bounded-query specification, privacy allocation and accuracy/privacy comparison. Include the scientific decision, actual evidence status, artifact identities and next discriminating action.

## Resources

- [Exact task source excerpts](references/source-excerpts.json)
- [Source reading guide](references/source-notes.md)
- [Scientific study record](templates/study-record.json)
