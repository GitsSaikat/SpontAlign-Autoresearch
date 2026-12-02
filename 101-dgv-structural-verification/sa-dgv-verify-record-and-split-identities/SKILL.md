---
name: sa-dgv-verify-record-and-split-identities
description: "Use when you need to detect duplicate identities and protected-partition overlap."
---

# Verify record identities and dataset partitions

## Inputs and scope

Start from the research question and available data, code and prior decisions. Recover intended use, units, source identities and authorized resources. Infer routine defaults and record them; ask only for indispensable missing intent or access. Read [the scientific contract](references/dgv-scientific-contract.md) and [shared execution contract](references/research-contract.md).

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Declare record, person/entity, source-document and derivative-example identities.
2. Construct an auditable mapping from derived records to original sources.
3. Check exact keys, normalized content hashes and relevant near-duplicate relationships across splits.
4. Resolve split boundaries at the intended independent unit before generation, annotation or learned transformation.
5. Preserve overlap findings and regenerate affected development artifacts after correcting partitions.

## Checks and failure handling

- Distinct row IDs do not establish independence when records share a person, document, generator seed source or duplicated content.
- Preserve original observations, rejected hypotheses, failed candidates and inconclusive results. Diagnose discrepancies within the declared budget and record every scientific or procedural amendment.
- Verify selected documented operations on a tiny case before scale-up. Distinguish source inspection, structural checks, synthetic tests, API execution and independent empirical confirmation.

## Deliverable

An identity lineage, overlap audit and corrected protected split manifest. Include the scientific decision, actual evidence status, artifact identities and next discriminating action.

## Resources

- [Exact task source excerpts](references/source-excerpts.json)
- [Source reading guide](references/source-notes.md)
- [Scientific study record](templates/study-record.json)
