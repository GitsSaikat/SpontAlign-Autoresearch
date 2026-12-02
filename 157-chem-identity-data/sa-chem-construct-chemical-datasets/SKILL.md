---
name: sa-chem-construct-chemical-datasets
description: "Use when you need to align chemical measurements with sample and condition metadata."
---

# Construct chemical research datasets

## Inputs and scope

Recover the chemical question, system/state definitions, physical conditions, existing evidence, code/data and resource budget. Infer routine defaults and record assumptions; ask only for indispensable intent, access or authorization. Read [the chemistry scientific contract](references/chem-scientific-contract.md), [shared execution contract](references/research-contract.md) and [method decision card](references/method-decision-card.md). Define the explanation or scientific decision this work could change.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Define chemical entities, preparations, assay runs, conditions, reference values and intended estimand.
2. Validate sample/structure joins, units, duplicates and one-to-many mappings before assembling features.
3. Preserve raw measurements, uncertainty, censoring, exclusions and preprocessing as separate lineage fields.
4. Audit study/batch/source selection and train/evaluation overlap at the intended independent-unit level.
5. Freeze versioned data objects and a reproducible raw-to-analysis transformation record.

## Checks and failure handling

- Repeated records of the same molecule/preparation can inflate evidence or leak across evaluation splits. Missing results are not zero activity.
- Verify a tiny supported case before scaling. Declare time, memory, candidate and precision caps; permit at most two diagnosed retries per new configuration within the total budget. Retain failed, adverse and inconclusive outcomes and protocol amendments.
- Separate chemical identity/conventions, source/API correctness, numerical verification, sampling, physical-model adequacy and independent experimental confirmation. Preserve preparation-level replication and the uncertainty attached to the actual claim.

## Deliverable

A condition-aware dataset contract and sample/feature lineage audit. Save actual commands, versions, resources, raw evidence, artifact identities, uncertainty, unresolved alternatives and one next discriminating action.

## Resources

- [Exact task source excerpts](references/source-excerpts.json)
- [Task source reading guide](references/source-notes.md)
- [Chemical study record](templates/study-record.json)
- [Chemical model and measurement record](templates/chemical-model.json)
