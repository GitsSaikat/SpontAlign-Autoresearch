---
name: sa-bio-compare-community-diversity
description: "Use when you need to test ecological diversity with valid sampling and dependence assumptions."
---

# Compare community diversity

## Inputs and scope

Recover the biological question, organism/context, existing evidence, code/data, prior decisions and resource budget. Infer routine defaults and record assumptions; ask only for indispensable intent, access or authorization. Read [the biology scientific contract](references/bio-scientific-contract.md), [shared execution contract](references/research-contract.md) and [method decision card](references/method-decision-card.md). Define the explanation or scientific decision this study could change.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Define diversity metric, taxonomic/phylogenetic scale, independent units and scientific comparison.
2. Assess coverage, depth, filtering and phylogenetic-tree compatibility before computing diversity.
3. Choose distances and null/inference procedures that respect repeated sampling and experimental design.
4. Check dispersion as well as location, and compare prespecified metric sensitivity.
5. Report effect sizes and uncertainty rather than assigning ecological meaning to an ordination picture alone.

## Checks and failure handling

- Group separation in ordination can reflect dispersion or depth; distance-based significance does not identify the responsible mechanism.
- Verify a tiny supported case before scaling. Declare time, memory, candidate and precision caps; allow at most two diagnosed retries per new configuration within the total budget. Preserve failed, adverse and inconclusive results and record amendments.
- Keep biological and technical replication distinct. Separate source/API correctness, numerical verification, assay validity, association, causal identification and independent mechanistic confirmation.

## Deliverable

A sampling-aware diversity report and ecological alternatives. Save actual commands, versions, resources, raw evidence, artifact identities, uncertainty, unresolved alternatives and one next discriminating action.

## Resources

- [Exact task source excerpts](references/source-excerpts.json)
- [Task source reading guide](references/source-notes.md)
- [Biological study record](templates/study-record.json)
- [Mechanism and measurement record](templates/biological-model.json)
