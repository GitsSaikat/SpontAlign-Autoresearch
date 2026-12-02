---
name: sa-bio-infer-amplicon-features
description: "Use when you need to construct defensible amplicon sequence features from documented inputs."
---

# Infer amplicon features

## Inputs and scope

Recover the biological question, organism/context, existing evidence, code/data, prior decisions and resource budget. Infer routine defaults and record assumptions; ask only for indispensable intent, access or authorization. Read [the biology scientific contract](references/bio-scientific-contract.md), [shared execution contract](references/research-contract.md) and [method decision card](references/method-decision-card.md). Define the explanation or scientific decision this study could change.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Define locus, primers, read orientation, sample provenance and expected sequence characteristics.
2. Inspect quality and nonbiological sequence handling before choosing documented filtering/error-learning steps.
3. Infer features and merge reads using justified overlap/error assumptions with retained read counts.
4. Audit chimera removal, taxonomy reference/version and stepwise sample retention.
5. Check controls and independent mixtures where supplied; preserve uncertain or dropped features.

## Checks and failure handling

- An exact amplicon sequence variant is not automatically a species, strain or viable organism.
- Verify a tiny supported case before scaling. Declare time, memory, candidate and precision caps; allow at most two diagnosed retries per new configuration within the total budget. Preserve failed, adverse and inconclusive results and record amendments.
- Keep biological and technical replication distinct. Separate source/API correctness, numerical verification, assay validity, association, causal identification and independent mechanistic confirmation.

## Deliverable

An amplicon processing ledger, feature table and control-based quality audit. Save actual commands, versions, resources, raw evidence, artifact identities, uncertainty, unresolved alternatives and one next discriminating action.

## Resources

- [Exact task source excerpts](references/source-excerpts.json)
- [Task source reading guide](references/source-notes.md)
- [Biological study record](templates/study-record.json)
- [Mechanism and measurement record](templates/biological-model.json)
