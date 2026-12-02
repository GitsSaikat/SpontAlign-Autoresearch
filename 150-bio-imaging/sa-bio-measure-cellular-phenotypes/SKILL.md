---
name: sa-bio-measure-cellular-phenotypes
description: "Use when you need to estimate biological phenotypes from images without pseudoreplication."
---

# Measure cellular phenotypes

## Inputs and scope

Recover the biological question, organism/context, existing evidence, code/data, prior decisions and resource budget. Infer routine defaults and record assumptions; ask only for indispensable intent, access or authorization. Read [the biology scientific contract](references/bio-scientific-contract.md), [shared execution contract](references/research-contract.md) and [method decision card](references/method-decision-card.md). Define the explanation or scientific decision this study could change.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Link each image feature to a biological construct, unit and acquisition/segmentation assumption.
2. Extract interpretable geometry, intensity or texture using frozen preprocessing and object definitions.
3. Aggregate or model fields/cells within the true treatment and biological sampling hierarchy.
4. Compare controls, nuisance sensitivity and independent validation of consequential phenotypes.
5. Report effect sizes with biological-unit uncertainty and keep exploratory feature search distinct.

## Checks and failure handling

- A predictive texture feature may track illumination, plate position or segmentation rather than a biological mechanism.
- Verify a tiny supported case before scaling. Declare time, memory, candidate and precision caps; allow at most two diagnosed retries per new configuration within the total budget. Preserve failed, adverse and inconclusive results and record amendments.
- Keep biological and technical replication distinct. Separate source/API correctness, numerical verification, assay validity, association, causal identification and independent mechanistic confirmation.

## Deliverable

A phenotype dictionary and biological-unit effect report. Save actual commands, versions, resources, raw evidence, artifact identities, uncertainty, unresolved alternatives and one next discriminating action.

## Resources

- [Exact task source excerpts](references/source-excerpts.json)
- [Task source reading guide](references/source-notes.md)
- [Biological study record](templates/study-record.json)
- [Mechanism and measurement record](templates/biological-model.json)
