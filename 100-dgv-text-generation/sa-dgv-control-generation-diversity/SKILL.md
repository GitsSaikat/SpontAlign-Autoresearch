---
name: sa-dgv-control-generation-diversity
description: "Use when you need to study how prompts, sampling and filters shape generated text distributions."
---

# Control generation diversity and selection

## Inputs and scope

Start from the research question and available data, code and prior decisions. Recover intended use, units, source identities and authorized resources. Infer routine defaults and record them; ask only for indispensable missing intent or access. Read [the scientific contract](references/dgv-scientific-contract.md) and [shared execution contract](references/research-contract.md).

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Define meaningful diversity across topics, styles, reasoning demands, sources and rare cases.
2. Vary one generation factor at a time or use a declared factorial design.
3. Measure lexical/semantic coverage, duplicates and quality before and after filtering.
4. Track prompt/model lineage and acceptance rates for each coverage cell.
5. Select a development recipe using joint quality/diversity evidence and confirm on independent tasks.

## Checks and failure handling

- High embedding dispersion can reflect noise; preserve task relevance and coverage alongside diversity scores.
- Preserve original observations, rejected hypotheses, failed candidates and inconclusive results. Diagnose discrepancies within the declared budget and record every scientific or procedural amendment.
- Verify selected documented operations on a tiny case before scale-up. Distinguish source inspection, structural checks, synthetic tests, API execution and independent empirical confirmation.

## Deliverable

A generation-factor study, selection ledger and quality/diversity tradeoff analysis. Include the scientific decision, actual evidence status, artifact identities and next discriminating action.

## Resources

- [Exact task source excerpts](references/source-excerpts.json)
- [Source reading guide](references/source-notes.md)
- [Scientific study record](templates/study-record.json)
