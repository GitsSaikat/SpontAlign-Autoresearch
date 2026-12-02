---
name: sa-study-semantic-corpora
description: "Use when you need to compare topic or semantic-representation hypotheses with Gensim."
---

# Study semantic corpora

## Inputs and scope

Recover the question, prior evidence, available code/data and resource budget. Infer routine defaults and record assumptions; ask only for indispensable intent, access or authorization. Read [the scientific contract](references/ml-gpu-scientific-contract.md), [execution contract](references/research-contract.md) and [documented scope](references/documented-scope.md). Define the scientific decision this work could change.

## Workflow

1. Define the corpus population, semantic question, document units and downstream evaluation target.
2. Build a versioned dictionary and streamed corpus using the retained definitions; fit vocabulary and transformations on development material.
3. Choose a documented TF-IDF, topic or embedding method and check tokenization, dimensionality and persistence on tiny inputs.
4. Compare bounded representation choices using held-out retrieval/task judgments, seed stability and interpretable corpus diagnostics.
5. Freeze the representation and challenge it on independent sources/time periods; separate semantic associations from explanations about the world.

## Checks and failure handling

- Topic coherence is one diagnostic, not complete validation of a topic interpretation. Corpus duplication, vocabulary selection and document leakage can dominate apparent gains.
- Verify one tiny known-answer case before scale-up. Keep finite resource and candidate budgets, record amendments and retain adverse, null and inconclusive results.
- Separate source inspection, analytical checks, synthetic/API execution, predictive performance and independent scientific confirmation.

## Deliverable

A versioned semantic corpus/model, held-out evaluation and interpretation audit. Save actual commands, versions, resources, evidence, artifact identities, unresolved alternatives and one next discriminating action.

## Resources

- [Complete task source excerpts](references/source-excerpts.json)
- [Source-use record](references/source-use.json)
- [Task source reading guide](references/source-notes.md)
- [Study record](templates/study-record.json)
