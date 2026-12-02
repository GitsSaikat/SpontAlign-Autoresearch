---
name: sa-dgv-study-simulation-error
description: "Use when you need to separate simulation variability from method differences."
---

# Study Monte Carlo error and estimator behavior

## Inputs and scope

Start from the research question and available data, code and prior decisions. Recover intended use, units, source identities and authorized resources. Infer routine defaults and record them; ask only for indispensable missing intent or access. Read [the scientific contract](references/dgv-scientific-contract.md) and [shared execution contract](references/research-contract.md).

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Define estimands, estimators, scenario parameters and independent repetition units.
2. Choose repetitions based on desired Monte Carlo precision and a fixed budget.
3. Use paired random scenarios for fair comparisons where their dependence is accounted for.
4. Compute bias, empirical variability, interval coverage and failure rates with Monte Carlo uncertainty.
5. Retain failed fits and assess whether excluding them changes the comparison.

## Checks and failure handling

- Treat repeated samples from a single fitted generator differently from independent generator fits.
- Preserve original observations, rejected hypotheses, failed candidates and inconclusive results. Diagnose discrepancies within the declared budget and record every scientific or procedural amendment.
- Verify selected documented operations on a tiny case before scale-up. Distinguish source inspection, structural checks, synthetic tests, API execution and independent empirical confirmation.

## Deliverable

A Monte Carlo design, complete repetition ledger and uncertainty-aware comparison. Include the scientific decision, actual evidence status, artifact identities and next discriminating action.

## Resources

- [Exact task source excerpts](references/source-excerpts.json)
- [Source reading guide](references/source-notes.md)
- [Scientific study record](templates/study-record.json)
