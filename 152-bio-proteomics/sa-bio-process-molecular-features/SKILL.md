---
name: sa-bio-process-molecular-features
description: "Use when you need to construct reproducible molecular features from spectra and chromatograms."
---

# Process mass-spectrometry features

## Inputs and scope

Recover the biological question, organism/context, existing evidence, code/data, prior decisions and resource budget. Infer routine defaults and record assumptions; ask only for indispensable intent, access or authorization. Read [the biology scientific contract](references/bio-scientific-contract.md), [shared execution contract](references/research-contract.md) and [method decision card](references/method-decision-card.md). Define the explanation or scientific decision this study could change.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Define feature identity, expected resolution and the biological comparison.
2. Choose documented peak processing, alignment and feature-detection methods with explicit tolerances.
3. Validate detection and correspondence against supplied standards or annotated examples.
4. Challenge parameters for split/merged peaks, batch effects, missing features and intensity-dependent errors.
5. Preserve feature lineage and distinguish measured features from assigned molecular identities.

## Checks and failure handling

- Retention-time alignment or mass similarity can join different analytes. A detected peak is not an identified metabolite.
- Verify a tiny supported case before scaling. Declare time, memory, candidate and precision caps; allow at most two diagnosed retries per new configuration within the total budget. Preserve failed, adverse and inconclusive results and record amendments.
- Keep biological and technical replication distinct. Separate source/API correctness, numerical verification, assay validity, association, causal identification and independent mechanistic confirmation.

## Deliverable

A feature-processing record with alignment and detection sensitivity. Save actual commands, versions, resources, raw evidence, artifact identities, uncertainty, unresolved alternatives and one next discriminating action.

## Resources

- [Exact task source excerpts](references/source-excerpts.json)
- [Task source reading guide](references/source-notes.md)
- [Biological study record](templates/study-record.json)
- [Mechanism and measurement record](templates/biological-model.json)
