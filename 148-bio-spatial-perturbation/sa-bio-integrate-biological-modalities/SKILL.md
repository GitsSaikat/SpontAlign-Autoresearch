---
name: sa-bio-integrate-biological-modalities
description: "Use when you need to combine molecular modalities without inventing cell correspondence."
---

# Integrate biological modalities

## Inputs and scope

Recover the biological question, organism/context, existing evidence, code/data, prior decisions and resource budget. Infer routine defaults and record assumptions; ask only for indispensable intent, access or authorization. Read [the biology scientific contract](references/bio-scientific-contract.md), [shared execution contract](references/research-contract.md) and [method decision card](references/method-decision-card.md). Define the explanation or scientific decision this study could change.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Define whether modalities measure the same cells, matched samples or separate cohorts.
2. Validate identifiers, missing modalities, measurement scales and modality-specific QC.
3. Choose an integration or prediction model consistent with the actual matching structure.
4. Compare single-modality baselines and test whether shared structure survives donor-held-out evaluation.
5. Report measured versus imputed quantities separately and identify unresolved biological interpretations.

## Checks and failure handling

- Cross-modality imputation does not turn an unmeasured protein or accessibility profile into observed evidence. Use MuData for its retained data-model definitions.
- Verify a tiny supported case before scaling. Declare time, memory, candidate and precision caps; allow at most two diagnosed retries per new configuration within the total budget. Preserve failed, adverse and inconclusive results and record amendments.
- Keep biological and technical replication distinct. Separate source/API correctness, numerical verification, assay validity, association, causal identification and independent mechanistic confirmation.

## Deliverable

A multimodal correspondence contract and held-out integration comparison. Save actual commands, versions, resources, raw evidence, artifact identities, uncertainty, unresolved alternatives and one next discriminating action.

## Resources

- [Exact task source excerpts](references/source-excerpts.json)
- [Task source reading guide](references/source-notes.md)
- [Biological study record](templates/study-record.json)
- [Mechanism and measurement record](templates/biological-model.json)
