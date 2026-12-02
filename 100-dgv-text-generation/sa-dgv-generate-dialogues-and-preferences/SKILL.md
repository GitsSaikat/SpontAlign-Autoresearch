---
name: sa-dgv-generate-dialogues-and-preferences
description: "Use when you need to construct dialogue and preference examples with explicit quality criteria."
---

# Generate dialogue and preference datasets

## Inputs and scope

Start from the research question and available data, code and prior decisions. Recover intended use, units, source identities and authorized resources. Infer routine defaults and record them; ask only for indispensable missing intent or access. Read [the scientific contract](references/dgv-scientific-contract.md) and [shared execution contract](references/research-contract.md).

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Define roles, task context, turn structure and preference rubric.
2. Create candidate responses with recorded model/prompt/decoding provenance.
3. Validate role ordering, context consistency and response/label alignment.
4. Separate generator suggestions, judge rankings and independently reviewed human preferences.
5. Audit order bias, style shortcuts and disagreement before freezing training pairs.

## Checks and failure handling

- A preferred response under an automatic judge is not automatically a verified correct response; retain separate correctness and preference labels.
- Preserve original observations, rejected hypotheses, failed candidates and inconclusive results. Diagnose discrepancies within the declared budget and record every scientific or procedural amendment.
- Verify selected documented operations on a tiny case before scale-up. Distinguish source inspection, structural checks, synthetic tests, API execution and independent empirical confirmation.

## Deliverable

A dialogue/preference dataset, rubric, provenance and reviewed ranking-error report. Include the scientific decision, actual evidence status, artifact identities and next discriminating action.

## Resources

- [Exact task source excerpts](references/source-excerpts.json)
- [Source reading guide](references/source-notes.md)
- [Scientific study record](templates/study-record.json)
