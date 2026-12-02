---
name: sa-bio-analyze-chromatin-accessibility
description: "Use when you need to interpret accessibility patterns with valid genomic and sample conventions."
---

# Analyze chromatin accessibility

## Inputs and scope

Recover the biological question, organism/context, existing evidence, code/data, prior decisions and resource budget. Infer routine defaults and record assumptions; ask only for indispensable intent, access or authorization. Read [the biology scientific contract](references/bio-scientific-contract.md), [shared execution contract](references/research-contract.md) and [method decision card](references/method-decision-card.md). Define the explanation or scientific decision this study could change.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Define reference assembly, fragments/features, cell/sample identities and the biological contrast.
2. Audit sequencing/QC and preprocessing prerequisites before selecting an accessible documented operation.
3. Construct or inspect accessibility representations with explicit genomic coordinates and depth effects.
4. Compare states or modalities using donor-aware controls and held-out evaluation.
5. Distinguish accessible regions, inferred regulation and experimentally established regulatory function.

## Checks and failure handling

- Work from supplied accessibility matrices and documented read/alignment operations; use SnapATAC2 only for the retained label-transfer definition and its stated embedding inputs.
- Verify a tiny supported case before scaling. Declare time, memory, candidate and precision caps; allow at most two diagnosed retries per new configuration within the total budget. Preserve failed, adverse and inconclusive results and record amendments.
- Keep biological and technical replication distinct. Separate source/API correctness, numerical verification, assay validity, association, causal identification and independent mechanistic confirmation.

## Deliverable

An accessibility evidence audit and documented matrix-level analysis. Save actual commands, versions, resources, raw evidence, artifact identities, uncertainty, unresolved alternatives and one next discriminating action.

## Resources

- [Exact task source excerpts](references/source-excerpts.json)
- [Task source reading guide](references/source-notes.md)
- [Biological study record](templates/study-record.json)
- [Mechanism and measurement record](templates/biological-model.json)
