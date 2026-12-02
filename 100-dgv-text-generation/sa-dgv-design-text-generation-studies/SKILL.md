---
name: sa-dgv-design-text-generation-studies
description: "Use when you need to generate text datasets from an explicit task and coverage specification."
---

# Design scientific text-generation datasets

## Inputs and scope

Start from the research question and available data, code and prior decisions. Recover intended use, units, source identities and authorized resources. Infer routine defaults and record them; ask only for indispensable missing intent or access. Read [the scientific contract](references/dgv-scientific-contract.md) and [shared execution contract](references/research-contract.md).

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Define intended tasks, document units, audiences, languages and coverage dimensions.
2. Choose source-grounded generation or clearly labeled fictional generation and record the distinction.
3. Freeze prompt families, seed inputs, model revisions and decoding settings.
4. Generate a small pilot and assess coverage, unsupported content, duplication and formatting.
5. Revise on development evidence and preserve a separate real or independently authored evaluation set.

## Checks and failure handling

- A large number of outputs from one prompt/model does not imply broad population coverage or independent evidence.
- Preserve original observations, rejected hypotheses, failed candidates and inconclusive results. Diagnose discrepancies within the declared budget and record every scientific or procedural amendment.
- Verify selected documented operations on a tiny case before scale-up. Distinguish source inspection, structural checks, synthetic tests, API execution and independent empirical confirmation.

## Deliverable

A generation protocol, coverage matrix, prompt lineage and evaluated pilot. Include the scientific decision, actual evidence status, artifact identities and next discriminating action.

## Resources

- [Exact task source excerpts](references/source-excerpts.json)
- [Source reading guide](references/source-notes.md)
- [Scientific study record](templates/study-record.json)
