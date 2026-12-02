---
name: sa-dgv-generate-multilingual-text
description: "Use when you need to create multilingual data while evaluating language-specific meaning and coverage."
---

# Generate and evaluate multilingual text

## Inputs and scope

Start from the research question and available data, code and prior decisions. Recover intended use, units, source identities and authorized resources. Infer routine defaults and record them; ask only for indispensable missing intent or access. Read [the scientific contract](references/dgv-scientific-contract.md) and [shared execution contract](references/research-contract.md).

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Define target languages, registers, domains and the population of intended users.
2. Choose translation, adaptation or native generation explicitly and preserve source-language links.
3. Generate balanced development samples with recorded prompts and model revisions.
4. Audit scripts, encoding, terminology, cultural referents and semantic equivalence using bilingual references.
5. Evaluate each language and relevant subgroup separately before selecting a pooled dataset.

## Checks and failure handling

- Semantic similarity alone does not establish equivalent meaning or quality across languages.
- Preserve original observations, rejected hypotheses, failed candidates and inconclusive results. Diagnose discrepancies within the declared budget and record every scientific or procedural amendment.
- Verify selected documented operations on a tiny case before scale-up. Distinguish source inspection, structural checks, synthetic tests, API execution and independent empirical confirmation.

## Deliverable

A multilingual coverage plan, language-specific audits and aligned provenance records. Include the scientific decision, actual evidence status, artifact identities and next discriminating action.

## Resources

- [Exact task source excerpts](references/source-excerpts.json)
- [Source reading guide](references/source-notes.md)
- [Scientific study record](templates/study-record.json)
