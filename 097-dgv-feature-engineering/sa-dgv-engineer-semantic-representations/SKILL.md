---
name: sa-dgv-engineer-semantic-representations
description: "Use when you need to use semantic representations as testable research measurements."
---

# Engineer semantic features and embeddings

## Inputs and scope

Start from the research question and available data, code and prior decisions. Recover intended use, units, source identities and authorized resources. Infer routine defaults and record them; ask only for indispensable missing intent or access. Read [the scientific contract](references/dgv-scientific-contract.md) and [shared execution contract](references/research-contract.md).

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Define the semantic relation and unit the representation should capture.
2. Choose a versioned encoder and document text preprocessing, pooling, normalization and similarity metric.
3. Keep corpus-trained projections, centroids or dimensionality reduction within development folds.
4. Compare lexical and semantic baselines on independently labeled pairs or task outcomes.
5. Audit domain, language and subgroup errors and preserve interpretation-changing examples.

## Checks and failure handling

- Embedding similarity is model-dependent evidence about text relation; it is not a direct measurement of factual truth or human agreement.
- Preserve original observations, rejected hypotheses, failed candidates and inconclusive results. Diagnose discrepancies within the declared budget and record every scientific or procedural amendment.
- Verify selected documented operations on a tiny case before scale-up. Distinguish source inspection, structural checks, synthetic tests, API execution and independent empirical confirmation.

## Deliverable

A representation contract, independent semantic evaluation and downstream feature study. Include the scientific decision, actual evidence status, artifact identities and next discriminating action.

## Resources

- [Exact task source excerpts](references/source-excerpts.json)
- [Source reading guide](references/source-notes.md)
- [Scientific study record](templates/study-record.json)
- [Feature research and lineage record](templates/feature-study.json)
