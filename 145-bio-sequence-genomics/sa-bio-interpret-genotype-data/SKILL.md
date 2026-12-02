---
name: sa-bio-interpret-genotype-data
description: "Use when you need to construct valid genotype summaries from variant files."
---

# Interpret genotype data

## Inputs and scope

Recover the biological question, organism/context, existing evidence, code/data, prior decisions and resource budget. Infer routine defaults and record assumptions; ask only for indispensable intent, access or authorization. Read [the biology scientific contract](references/bio-scientific-contract.md), [shared execution contract](references/research-contract.md) and [method decision card](references/method-decision-card.md). Define the explanation or scientific decision this study could change.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Inspect VCF/BCF schema, reference/alternate alleles, ploidy, phasing, filters and missing-call conventions.
2. Normalize the representation only under documented assumptions and retain original variant identities.
3. Test dosage, multiallelic, haploid, missing and phased cases on a tiny fixture.
4. Compute summaries with explicit denominators and missingness/quality rules by sample and locus.
5. Preserve representation and selection uncertainty; defer functional or causal interpretation to independent evidence.

## Checks and failure handling

- Missing genotypes are not reference homozygotes. Diploid encodings and alternate-allele frequencies cannot be assumed for every organism or locus.
- Verify a tiny supported case before scaling. Declare time, memory, candidate and precision caps; allow at most two diagnosed retries per new configuration within the total budget. Preserve failed, adverse and inconclusive results and record amendments.
- Keep biological and technical replication distinct. Separate source/API correctness, numerical verification, assay validity, association, causal identification and independent mechanistic confirmation.

## Deliverable

A genotype representation contract and auditable summary table. Save actual commands, versions, resources, raw evidence, artifact identities, uncertainty, unresolved alternatives and one next discriminating action.

## Resources

- [Exact task source excerpts](references/source-excerpts.json)
- [Task source reading guide](references/source-notes.md)
- [Biological study record](templates/study-record.json)
- [Mechanism and measurement record](templates/biological-model.json)
