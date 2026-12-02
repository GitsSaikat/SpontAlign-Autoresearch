---
name: sa-dgv-verify-generated-factual-support
description: "Use when you need to evaluate factual claims separately from fluent or schema-valid text."
---

# Verify generated text against evidence

## Inputs and scope

Start from the research question and available data, code and prior decisions. Recover intended use, units, source identities and authorized resources. Infer routine defaults and record them; ask only for indispensable missing intent or access. Read [the scientific contract](references/dgv-scientific-contract.md) and [shared execution contract](references/research-contract.md).

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Define source-grounded correctness, answerability and citation requirements for the task.
2. Split outputs into checkable claims linked to exact source passages.
3. Apply documented faithfulness/reference metrics with frozen evaluator configurations.
4. Audit source contradictions, omitted qualifiers and unsupported details on a stratified independent review sample.
5. Record evaluator errors and retain claim-level supported, contradicted or unresolved status.

## Checks and failure handling

- An evaluator agreement score is a measurement with its own error; do not use the same generator output as its independent reference.
- Preserve original observations, rejected hypotheses, failed candidates and inconclusive results. Diagnose discrepancies within the declared budget and record every scientific or procedural amendment.
- Verify selected documented operations on a tiny case before scale-up. Distinguish source inspection, structural checks, synthetic tests, API execution and independent empirical confirmation.

## Deliverable

A claim-source verification dataset, reviewed evaluator calibration and factual error record. Include the scientific decision, actual evidence status, artifact identities and next discriminating action.

## Resources

- [Exact task source excerpts](references/source-excerpts.json)
- [Source reading guide](references/source-notes.md)
- [Scientific study record](templates/study-record.json)
