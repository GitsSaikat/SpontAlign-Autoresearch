---
name: sa-bio-define-evolutionary-sampling
description: "Use when you need to preserve ancestry and sampling meaning in evolutionary datasets."
---

# Define evolutionary sampling

## Inputs and scope

Recover the biological question, organism/context, existing evidence, code/data, prior decisions and resource budget. Infer routine defaults and record assumptions; ask only for indispensable intent, access or authorization. Read [the biology scientific contract](references/bio-scientific-contract.md), [shared execution contract](references/research-contract.md) and [method decision card](references/method-decision-card.md). Define the explanation or scientific decision this study could change.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Define species/populations, sampling times, geography, independent units and evolutionary question.
2. Audit relatedness, population structure, ascertainment, coverage and reference/annotation bias.
3. Preserve individual versus haplotype identity and metadata with explicit provenance.
4. Choose comparison and inference units matching shared ancestry and the sampling design.
5. Report unsupported population/time transfer and missing sampling information.

## Checks and failure handling

- Many loci or sequences from related individuals are not independent population replications.
- Verify a tiny supported case before scaling. Declare time, memory, candidate and precision caps; allow at most two diagnosed retries per new configuration within the total budget. Preserve failed, adverse and inconclusive results and record amendments.
- Keep biological and technical replication distinct. Separate source/API correctness, numerical verification, assay validity, association, causal identification and independent mechanistic confirmation.

## Deliverable

An evolutionary sampling contract and bias audit. Save actual commands, versions, resources, raw evidence, artifact identities, uncertainty, unresolved alternatives and one next discriminating action.

## Resources

- [Exact task source excerpts](references/source-excerpts.json)
- [Task source reading guide](references/source-notes.md)
- [Biological study record](templates/study-record.json)
- [Mechanism and measurement record](templates/biological-model.json)
