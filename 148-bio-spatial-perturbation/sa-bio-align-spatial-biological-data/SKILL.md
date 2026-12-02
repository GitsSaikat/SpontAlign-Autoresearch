---
name: sa-bio-align-spatial-biological-data
description: "Use when you need to preserve physical correspondence across tissue images and molecular measurements."
---

# Align spatial biological data

## Inputs and scope

Recover the biological question, organism/context, existing evidence, code/data, prior decisions and resource budget. Infer routine defaults and record assumptions; ask only for indispensable intent, access or authorization. Read [the biology scientific contract](references/bio-scientific-contract.md), [shared execution contract](references/research-contract.md) and [method decision card](references/method-decision-card.md). Define the explanation or scientific decision this study could change.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Define tissue/specimen identity, coordinate frames, physical scales and the biological comparison.
2. Inspect segmentation, image, spot/cell and molecular-table mappings before transformations.
3. Validate registration with landmarks and held-out alignment checks while retaining original coordinates.
4. Propagate registration, segmentation and resolution uncertainty into downstream spatial claims.
5. Freeze transforms and report regions or modalities with unsupported correspondence.

## Checks and failure handling

- A visually plausible overlay can assign molecules to the wrong cells. Pixel coordinates and physical distances are not interchangeable.
- Verify a tiny supported case before scaling. Declare time, memory, candidate and precision caps; allow at most two diagnosed retries per new configuration within the total budget. Preserve failed, adverse and inconclusive results and record amendments.
- Keep biological and technical replication distinct. Separate source/API correctness, numerical verification, assay validity, association, causal identification and independent mechanistic confirmation.

## Deliverable

A spatial alignment contract and registration uncertainty audit. Save actual commands, versions, resources, raw evidence, artifact identities, uncertainty, unresolved alternatives and one next discriminating action.

## Resources

- [Exact task source excerpts](references/source-excerpts.json)
- [Task source reading guide](references/source-notes.md)
- [Biological study record](templates/study-record.json)
- [Mechanism and measurement record](templates/biological-model.json)
