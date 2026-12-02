---
name: sa-dgv-measure-text-diversity-and-coverage
description: "Use when you need to evaluate whether generated text covers the intended task distribution."
---

# Measure text diversity and coverage

## Inputs and scope

Start from the research question and available data, code and prior decisions. Recover intended use, units, source identities and authorized resources. Infer routine defaults and record them; ask only for indispensable missing intent or access. Read [the scientific contract](references/dgv-scientific-contract.md) and [shared execution contract](references/research-contract.md).

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Define coverage dimensions including topics, languages, difficulty, contexts and rare cases.
2. Measure lexical redundancy, semantic neighborhoods and source diversity with frozen models.
3. Compare generated coverage to independently sampled real/reference material.
4. Inspect low-density regions and near-duplicate clusters through source-linked examples.
5. Relate diversity differences to task utility and quality rather than rewarding dispersion alone.

## Checks and failure handling

- Embedding geometry and token counts depend on preprocessing and model choice; preserve those identities.
- Preserve original observations, rejected hypotheses, failed candidates and inconclusive results. Diagnose discrepancies within the declared budget and record every scientific or procedural amendment.
- Verify selected documented operations on a tiny case before scale-up. Distinguish source inspection, structural checks, synthetic tests, API execution and independent empirical confirmation.

## Deliverable

A coverage/diversity profile, reference comparison and underrepresented-case study. Include the scientific decision, actual evidence status, artifact identities and next discriminating action.

## Resources

- [Exact task source excerpts](references/source-excerpts.json)
- [Source reading guide](references/source-notes.md)
- [Scientific study record](templates/study-record.json)
