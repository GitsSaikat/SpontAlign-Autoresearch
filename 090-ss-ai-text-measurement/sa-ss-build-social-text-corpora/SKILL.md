---
name: sa-ss-build-social-text-corpora
description: "Use when you need to construct analyzable corpora with preserved social context."
---

# Build contextualized social text corpora

## Inputs and scope

Start from the researcher’s question and available project materials. Recover the population, unit, prior decisions, authorized resources and relevant evidence. Infer routine defaults and record them; ask only for indispensable missing intent or access. Read [the scientific contract](references/ss-scientific-contract.md) and [shared execution contract](references/research-contract.md).

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Declare document, speaker, conversation, organization and date units with collection provenance.
2. Preserve original text and metadata while specifying normalization and language handling.
3. Use documented corpus and token operations; inspect examples before applying dictionaries or weights.
4. Split documents by source/person/time before learning data-dependent vocabulary or preprocessing.
5. Audit how filtering and token choices change coverage across social groups and source types.

## Checks and failure handling

- Document counts and speaker counts imply different denominators; retain context needed to interpret excerpts.
- Preserve original observations, rejected explanations and all completed outcomes. Diagnose discrepancies within the declared budget and record changes to the question, measurement or assumptions.
- Verify the selected documented operation on a small case before scale-up. Keep simulated, source-inspected, structurally checked and actually executed evidence separately labeled.

## Deliverable

A versioned corpus specification, preprocessing audit and source-aware partitions. Include the evidence status, source/analysis identities, decision record and next discriminating action.

## Resources

- [Exact task source excerpts](references/source-excerpts.json)
- [Source reading guide](references/source-notes.md)
- [Scientific study record](templates/study-record.json)
