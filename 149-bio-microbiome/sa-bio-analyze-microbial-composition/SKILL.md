---
name: sa-bio-analyze-microbial-composition
description: "Use when you need to compare microbial communities without confusing relative and absolute abundance."
---

# Analyze microbial composition

## Inputs and scope

Recover the biological question, organism/context, existing evidence, code/data, prior decisions and resource budget. Infer routine defaults and record assumptions; ask only for indispensable intent, access or authorization. Read [the biology scientific contract](references/bio-scientific-contract.md), [shared execution contract](references/research-contract.md) and [method decision card](references/method-decision-card.md). Define the explanation or scientific decision this study could change.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Define sampling unit, community table, taxonomic resolution and relative/absolute target.
2. Inspect zeros, library sizes, detection, contamination and covariates before transformations.
3. Choose compositional or count-model comparisons justified by the sampling process and independent-unit structure.
4. Test sensitivity to zero handling, filtering, taxonomy aggregation and reference choices.
5. Report supported relative contrasts and require external abundance evidence for absolute-growth claims.

## Checks and failure handling

- A taxon can increase in relative abundance while its absolute abundance is unchanged or decreases.
- Verify a tiny supported case before scaling. Declare time, memory, candidate and precision caps; allow at most two diagnosed retries per new configuration within the total budget. Preserve failed, adverse and inconclusive results and record amendments.
- Keep biological and technical replication distinct. Separate source/API correctness, numerical verification, assay validity, association, causal identification and independent mechanistic confirmation.

## Deliverable

A compositional comparison with explicit denominators and biological scope. Save actual commands, versions, resources, raw evidence, artifact identities, uncertainty, unresolved alternatives and one next discriminating action.

## Resources

- [Exact task source excerpts](references/source-excerpts.json)
- [Task source reading guide](references/source-notes.md)
- [Biological study record](templates/study-record.json)
- [Mechanism and measurement record](templates/biological-model.json)
