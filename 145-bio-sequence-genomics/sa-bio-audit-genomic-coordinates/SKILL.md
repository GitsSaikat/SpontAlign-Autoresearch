---
name: sa-bio-audit-genomic-coordinates
description: "Use when you need to prevent reference and interval errors in genomic comparisons."
---

# Audit genomic coordinates

## Inputs and scope

Recover the biological question, organism/context, existing evidence, code/data, prior decisions and resource budget. Infer routine defaults and record assumptions; ask only for indispensable intent, access or authorization. Read [the biology scientific contract](references/bio-scientific-contract.md), [shared execution contract](references/research-contract.md) and [method decision card](references/method-decision-card.md). Define the explanation or scientific decision this study could change.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Record assembly, accession/version, contig naming, indexing, interval closure and strand conventions.
2. Trace coordinates through alignments, annotations, sequences and variant records without silent conversion.
3. Check boundary, empty, reverse-strand and spliced cases against a small known reference.
4. Audit overlap/join cardinalities and resolve assembly mismatches before comparing loci.
5. Preserve original positions and every conversion rule; reject unsupported cross-assembly equivalence.

## Checks and failure handling

- A one-base shift or contig-name match can create plausible but wrong biological annotations. A coordinate conversion does not establish homologous function.
- Verify a tiny supported case before scaling. Declare time, memory, candidate and precision caps; allow at most two diagnosed retries per new configuration within the total budget. Preserve failed, adverse and inconclusive results and record amendments.
- Keep biological and technical replication distinct. Separate source/API correctness, numerical verification, assay validity, association, causal identification and independent mechanistic confirmation.

## Deliverable

A reference/coordinate dictionary and tested interval mapping. Save actual commands, versions, resources, raw evidence, artifact identities, uncertainty, unresolved alternatives and one next discriminating action.

## Resources

- [Exact task source excerpts](references/source-excerpts.json)
- [Task source reading guide](references/source-notes.md)
- [Biological study record](templates/study-record.json)
- [Mechanism and measurement record](templates/biological-model.json)
