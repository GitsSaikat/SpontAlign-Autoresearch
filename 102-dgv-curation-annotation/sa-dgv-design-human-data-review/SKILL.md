---
name: sa-dgv-design-human-data-review
description: "Use when you need to construct a review process that evaluates generated data independently."
---

# Design human review and annotation

## Inputs and scope

Start from the research question and available data, code and prior decisions. Recover intended use, units, source identities and authorized resources. Infer routine defaults and record them; ask only for indispensable missing intent or access. Read [the scientific contract](references/dgv-scientific-contract.md) and [shared execution contract](references/research-contract.md).

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Define annotation questions, rubric, uncertainty options and reviewer context.
2. Sample by source, class, subgroup, generation recipe and suspected error type with known review-selection probabilities.
3. Keep model suggestions separate from reviewer responses and blind reviewers when feasible.
4. Record disagreement, adjudication and versioned guideline changes.
5. Estimate quality with the sampling design accounted for and retain all original annotations.

## Checks and failure handling

- A risk-enriched review sample cannot estimate population error by an unweighted average without a justified adjustment.
- Preserve original observations, rejected hypotheses, failed candidates and inconclusive results. Diagnose discrepancies within the declared budget and record every scientific or procedural amendment.
- Verify selected documented operations on a tiny case before scale-up. Distinguish source inspection, structural checks, synthetic tests, API execution and independent empirical confirmation.

## Deliverable

A review protocol, sampling record, annotation dataset and adjudication ledger. Include the scientific decision, actual evidence status, artifact identities and next discriminating action.

## Resources

- [Exact task source excerpts](references/source-excerpts.json)
- [Source reading guide](references/source-notes.md)
- [Scientific study record](templates/study-record.json)
