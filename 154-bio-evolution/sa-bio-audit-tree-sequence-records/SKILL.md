---
name: sa-bio-audit-tree-sequence-records
description: "Use when you need to preserve tree-sequence metadata and genomic interval semantics."
---

# Audit tree-sequence records

## Inputs and scope

Recover the biological question, organism/context, existing evidence, code/data, prior decisions and resource budget. Infer routine defaults and record assumptions; ask only for indispensable intent, access or authorization. Read [the biology scientific contract](references/bio-scientific-contract.md), [shared execution contract](references/research-contract.md) and [method decision card](references/method-decision-card.md). Define the explanation or scientific decision this study could change.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Define individual, population, sample/node and genomic interval meanings before record manipulation.
2. Validate metadata schemas, units, provenance and interval closure conventions on a tiny example.
3. Check node/sample mappings and any transformations against the actual documented installed API.
4. Preserve original identities and verify intended invariants after serialization or supported transformations.
5. Deliver the documented metadata and interval checks with their coordinate and identity conventions.

## Checks and failure handling

- The supplied tskit collection is mainly metadata/interval source, not complete tree-statistics or simplification documentation.
- Verify a tiny supported case before scaling. Declare time, memory, candidate and precision caps; allow at most two diagnosed retries per new configuration within the total budget. Preserve failed, adverse and inconclusive results and record amendments.
- Keep biological and technical replication distinct. Separate source/API correctness, numerical verification, assay validity, association, causal identification and independent mechanistic confirmation.

## Deliverable

A tree-sequence representation audit and supported-operation record. Save actual commands, versions, resources, raw evidence, artifact identities, uncertainty, unresolved alternatives and one next discriminating action.

## Resources

- [Exact task source excerpts](references/source-excerpts.json)
- [Task source reading guide](references/source-notes.md)
- [Biological study record](templates/study-record.json)
- [Mechanism and measurement record](templates/biological-model.json)
