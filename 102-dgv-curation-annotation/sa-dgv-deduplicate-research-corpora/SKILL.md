---
name: sa-dgv-deduplicate-research-corpora
description: "Use when you need to remove redundant text with explicit scientific sampling consequences."
---

# Deduplicate text research corpora

## Inputs and scope

Start from the research question and available data, code and prior decisions. Recover intended use, units, source identities and authorized resources. Infer routine defaults and record them; ask only for indispensable missing intent or access. Read [the scientific contract](references/dgv-scientific-contract.md) and [shared execution contract](references/research-contract.md).

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Define exact, URL, sentence, fuzzy and semantic duplicate relations for the intended unit.
2. Inspect documented deduplication components and assemble only supported stages.
3. Compare thresholds and representative-retention rules on labeled duplicate/nonduplicate pairs.
4. Deduplicate across split boundaries before final training partitions and track component membership.
5. Measure coverage, subgroup and source changes after deduplication, preserving the original corpus and mapping.

## Checks and failure handling

- Repeated wording can be a meaningful observation in discourse research; distinguish training redundancy from substantive frequency.
- Preserve original observations, rejected hypotheses, failed candidates and inconclusive results. Diagnose discrepancies within the declared budget and record every scientific or procedural amendment.
- Verify selected documented operations on a tiny case before scale-up. Distinguish source inspection, structural checks, synthetic tests, API execution and independent empirical confirmation.

## Deliverable

A deduplication policy, cluster mapping, error audit and coverage-change assessment. Include the scientific decision, actual evidence status, artifact identities and next discriminating action.

## Resources

- [Exact task source excerpts](references/source-excerpts.json)
- [Source reading guide](references/source-notes.md)
- [Scientific study record](templates/study-record.json)
