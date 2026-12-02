---
name: sa-extract-linguistic-evidence
description: "Use when you need to build and validate a spaCy extraction or linguistic annotation pipeline."
---

# Extract linguistic evidence

## Inputs and scope

Recover the question, prior evidence, available code/data and resource budget. Infer routine defaults and record assumptions; ask only for indispensable intent, access or authorization. Read [the scientific contract](references/ml-gpu-scientific-contract.md), [execution contract](references/research-contract.md) and [documented scope](references/documented-scope.md). Define the scientific decision this work could change.

## Workflow

1. Define the extraction question, annotation unit, language/domain, ontology and intended evidence use.
2. Choose retained rule-based or learned pipeline components and preserve text, token, span and character-offset conventions.
3. Check hand-labelled boundary cases, overlapping spans and serialization before fitting or scaling.
4. Train/tune within document/source-aware development splits and inspect entity/span errors with the documented scoring definitions.
5. Freeze the pipeline and validate on independent documents or domains; carry extracted evidence with its source offsets and annotation uncertainty.

## Checks and failure handling

- Extraction confidence and correct syntax do not establish factual truth. Preserve annotation alignment and source-document independence in evaluation.
- Verify one tiny known-answer case before scale-up. Keep finite resource and candidate budgets, record amendments and retain adverse, null and inconclusive results.
- Separate source inspection, analytical checks, synthetic/API execution, predictive performance and independent scientific confirmation.

## Deliverable

An auditable linguistic pipeline with span-level evidence and an independent error analysis. Save actual commands, versions, resources, evidence, artifact identities, unresolved alternatives and one next discriminating action.

## Resources

- [Complete task source excerpts](references/source-excerpts.json)
- [Source-use record](references/source-use.json)
- [Task source reading guide](references/source-notes.md)
- [Study record](templates/study-record.json)
