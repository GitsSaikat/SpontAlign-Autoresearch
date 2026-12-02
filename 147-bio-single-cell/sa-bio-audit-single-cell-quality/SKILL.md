---
name: sa-bio-audit-single-cell-quality
description: "Use when you need to evaluate cell-level quality without erasing biological states."
---

# Audit single-cell quality

## Inputs and scope

Recover the biological question, organism/context, existing evidence, code/data, prior decisions and resource budget. Infer routine defaults and record assumptions; ask only for indispensable intent, access or authorization. Read [the biology scientific contract](references/bio-scientific-contract.md), [shared execution contract](references/research-contract.md) and [method decision card](references/method-decision-card.md). Define the explanation or scientific decision this study could change.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Recover donor, preparation, chemistry, tissue and cell-barcode provenance.
2. Inspect counts, detected features, mitochondrial/background signals and sample-specific distributions.
3. Assess doublets, ambient contamination and filtering choices using appropriate controls and biological context.
4. Apply prespecified sample-aware QC and audit how exclusions alter cell populations and condition balance.
5. Preserve raw counts, exclusion reasons and alternate plausible thresholds for sensitivity analysis.

## Checks and failure handling

- High mitochondrial fraction or low counts can reflect real biology as well as damaged cells; universal cutoffs can select the desired outcome.
- Verify a tiny supported case before scaling. Declare time, memory, candidate and precision caps; allow at most two diagnosed retries per new configuration within the total budget. Preserve failed, adverse and inconclusive results and record amendments.
- Keep biological and technical replication distinct. Separate source/API correctness, numerical verification, assay validity, association, causal identification and independent mechanistic confirmation.

## Deliverable

A cell/sample QC report and transparent exclusion ledger. Save actual commands, versions, resources, raw evidence, artifact identities, uncertainty, unresolved alternatives and one next discriminating action.

## Resources

- [Exact task source excerpts](references/source-excerpts.json)
- [Task source reading guide](references/source-notes.md)
- [Biological study record](templates/study-record.json)
- [Mechanism and measurement record](templates/biological-model.json)
