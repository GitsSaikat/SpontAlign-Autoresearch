---
name: sa-dgv-curate-text-quality
description: "Use when you need to filter text corpora while preserving task-relevant diversity."
---

# Curate text quality and coverage

## Inputs and scope

Start from the research question and available data, code and prior decisions. Recover intended use, units, source identities and authorized resources. Infer routine defaults and record them; ask only for indispensable missing intent or access. Read [the scientific contract](references/dgv-scientific-contract.md) and [shared execution contract](references/research-contract.md).

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Define quality for the intended task, language, genre and user population.
2. Create a reviewed reference sample spanning rare, noisy and unconventional but valid texts.
3. Compare documented filters and descriptors using false rejection and false acceptance by slice.
4. Track acceptance rates, source composition and downstream performance across filter settings.
5. Freeze the selected development policy and retain rejected-example evidence for future audits.

## Checks and failure handling

- A filter trained on one register may remove valid dialect or domain language; evaluate the retained population explicitly.
- Preserve original observations, rejected hypotheses, failed candidates and inconclusive results. Diagnose discrepancies within the declared budget and record every scientific or procedural amendment.
- Verify selected documented operations on a tiny case before scale-up. Distinguish source inspection, structural checks, synthetic tests, API execution and independent empirical confirmation.

## Deliverable

A reviewed filtering study, slice metrics and a provenance-preserving curated corpus. Include the scientific decision, actual evidence status, artifact identities and next discriminating action.

## Resources

- [Exact task source excerpts](references/source-excerpts.json)
- [Source reading guide](references/source-notes.md)
- [Scientific study record](templates/study-record.json)
