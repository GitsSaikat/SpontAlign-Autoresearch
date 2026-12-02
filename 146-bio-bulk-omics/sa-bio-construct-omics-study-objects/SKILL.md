---
name: sa-bio-construct-omics-study-objects
description: "Use when you need to align assay matrices with biological samples and features."
---

# Construct omics study objects

## Inputs and scope

Recover the biological question, organism/context, existing evidence, code/data, prior decisions and resource budget. Infer routine defaults and record assumptions; ask only for indispensable intent, access or authorization. Read [the biology scientific contract](references/bio-scientific-contract.md), [shared execution contract](references/research-contract.md) and [method decision card](references/method-decision-card.md). Define the explanation or scientific decision this study could change.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Define assay scale, feature identifiers, sample identities and the biological design.
2. Align matrix dimensions to metadata using explicit keys and validated one-to-one or intended many-to-one joins.
3. Preserve counts, transformations, feature annotations, batches and missingness in separate named fields.
4. Test subsetting, concatenation and serialization without changing sample/feature correspondence.
5. Freeze raw and analysis objects with provenance, transformations and a sample-flow record.

## Checks and failure handling

- A matrix with valid dimensions may still pair the wrong samples or mix raw counts with normalized values.
- Verify a tiny supported case before scaling. Declare time, memory, candidate and precision caps; allow at most two diagnosed retries per new configuration within the total budget. Preserve failed, adverse and inconclusive results and record amendments.
- Keep biological and technical replication distinct. Separate source/API correctness, numerical verification, assay validity, association, causal identification and independent mechanistic confirmation.

## Deliverable

A validated assay object and sample/feature lineage record. Save actual commands, versions, resources, raw evidence, artifact identities, uncertainty, unresolved alternatives and one next discriminating action.

## Resources

- [Exact task source excerpts](references/source-excerpts.json)
- [Task source reading guide](references/source-notes.md)
- [Biological study record](templates/study-record.json)
- [Mechanism and measurement record](templates/biological-model.json)
