---
name: sa-bio-compare-phylogenetic-hypotheses
description: "Use when you need to evaluate evolutionary relationships with explicit sequence-model assumptions."
---

# Compare phylogenetic hypotheses

## Inputs and scope

Recover the biological question, organism/context, existing evidence, code/data, prior decisions and resource budget. Infer routine defaults and record assumptions; ask only for indispensable intent, access or authorization. Read [the biology scientific contract](references/bio-scientific-contract.md), [shared execution contract](references/research-contract.md) and [method decision card](references/method-decision-card.md). Define the explanation or scientific decision this study could change.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Define taxa, loci, alignment provenance and competing evolutionary relationships.
2. Inspect homology, alignment uncertainty, missingness and model assumptions before tree inference or comparison.
3. Use only documented supported procedures and retain rooting and branch-unit conventions.
4. Challenge relationships across loci, alignments, models and relevant sampling choices.
5. Report uncertainty and separate gene-tree evidence from species history or functional causation.

## Checks and failure handling

- High support conditional on one alignment/model does not exclude systematic error, recombination or gene/species-tree discordance.
- Verify a tiny supported case before scaling. Declare time, memory, candidate and precision caps; allow at most two diagnosed retries per new configuration within the total budget. Preserve failed, adverse and inconclusive results and record amendments.
- Keep biological and technical replication distinct. Separate source/API correctness, numerical verification, assay validity, association, causal identification and independent mechanistic confirmation.

## Deliverable

A phylogenetic hypothesis comparison and uncertainty record. Save actual commands, versions, resources, raw evidence, artifact identities, uncertainty, unresolved alternatives and one next discriminating action.

## Resources

- [Exact task source excerpts](references/source-excerpts.json)
- [Task source reading guide](references/source-notes.md)
- [Biological study record](templates/study-record.json)
- [Mechanism and measurement record](templates/biological-model.json)
