---
name: sa-dgv-generate-source-grounded-text
description: "Use when you need to derive text examples whose claims can be traced to source material."
---

# Generate source-grounded text and question-answer pairs

## Inputs and scope

Start from the research question and available data, code and prior decisions. Recover intended use, units, source identities and authorized resources. Infer routine defaults and record them; ask only for indispensable missing intent or access. Read [the scientific contract](references/dgv-scientific-contract.md) and [shared execution contract](references/research-contract.md).

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Freeze authorized source documents and assign stable source/passage IDs.
2. Define answerability, citation granularity, allowed transformations and negative examples.
3. Generate examples while preserving source spans, prompts and raw outputs.
4. Check factual support, answer correctness and ambiguity independently of output formatting.
5. Audit a stratified human-reviewed sample and preserve unsupported or unanswerable cases as evaluation evidence.

## Checks and failure handling

- Judge scores estimate support under an evaluator; retain source citations and human reference evidence for consequential factual claims.
- Preserve original observations, rejected hypotheses, failed candidates and inconclusive results. Diagnose discrepancies within the declared budget and record every scientific or procedural amendment.
- Verify selected documented operations on a tiny case before scale-up. Distinguish source inspection, structural checks, synthetic tests, API execution and independent empirical confirmation.

## Deliverable

A source-linked generation dataset, support audit and error taxonomy. Include the scientific decision, actual evidence status, artifact identities and next discriminating action.

## Resources

- [Exact task source excerpts](references/source-excerpts.json)
- [Source reading guide](references/source-notes.md)
- [Scientific study record](templates/study-record.json)
- [Task-specific operational record](templates/claim-source-record.json)
