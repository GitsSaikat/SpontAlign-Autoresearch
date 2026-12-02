---
name: sa-bio-analyze-immune-repertoires
description: "Use when you need to compare receptor repertoires with explicit clonotype and sampling assumptions."
---

# Analyze immune repertoires

## Inputs and scope

Recover the biological question, organism/context, existing evidence, code/data, prior decisions and resource budget. Infer routine defaults and record assumptions; ask only for indispensable intent, access or authorization. Read [the biology scientific contract](references/bio-scientific-contract.md), [shared execution contract](references/research-contract.md) and [method decision card](references/method-decision-card.md). Define the explanation or scientific decision this study could change.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Define sample/donor units, receptor assay, chain-pairing rules and clonotype definition.
2. Audit productive chains, missing/multiple chains, sequencing depth and expression-data matching.
3. Compute prespecified diversity, expansion or repertoire comparisons under appropriate sampling assumptions.
4. Assess robustness to clonotype thresholds, coverage, donor heterogeneity and selected populations.
5. Report receptor-pattern associations separately from antigen specificity or functional immune response.

## Checks and failure handling

- Shared receptor sequence or expansion does not alone establish shared antigen specificity. Cells from one clone are not independent donor evidence.
- Verify a tiny supported case before scaling. Declare time, memory, candidate and precision caps; allow at most two diagnosed retries per new configuration within the total budget. Preserve failed, adverse and inconclusive results and record amendments.
- Keep biological and technical replication distinct. Separate source/API correctness, numerical verification, assay validity, association, causal identification and independent mechanistic confirmation.

## Deliverable

A repertoire comparison with clonotype sensitivity and functional validation priorities. Save actual commands, versions, resources, raw evidence, artifact identities, uncertainty, unresolved alternatives and one next discriminating action.

## Resources

- [Exact task source excerpts](references/source-excerpts.json)
- [Task source reading guide](references/source-notes.md)
- [Biological study record](templates/study-record.json)
- [Mechanism and measurement record](templates/biological-model.json)
