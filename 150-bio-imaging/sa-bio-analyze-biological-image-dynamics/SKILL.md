---
name: sa-bio-analyze-biological-image-dynamics
description: "Use when you need to interpret time-lapse observations with calibrated tracking and sampling."
---

# Analyze biological image dynamics

## Inputs and scope

Recover the biological question, organism/context, existing evidence, code/data, prior decisions and resource budget. Infer routine defaults and record assumptions; ask only for indispensable intent, access or authorization. Read [the biology scientific contract](references/bio-scientific-contract.md), [shared execution contract](references/research-contract.md) and [method decision card](references/method-decision-card.md). Define the explanation or scientific decision this study could change.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Define tracked entity, time/length scales, sampling interval and biological event of interest.
2. Inspect drift, registration, missed detections, photobleaching and object correspondence.
3. Validate any tracking algorithm against annotated trajectories; treat napari track display as visualization, not tracking inference.
4. Estimate motion or event summaries with temporal dependence, censoring and lineage structure preserved.
5. Challenge findings under tracking uncertainty and report biological replicates separately from frames.

## Checks and failure handling

- A displayed track is not verified object identity, and repeated frames cannot substitute for independently sampled specimens.
- Verify a tiny supported case before scaling. Declare time, memory, candidate and precision caps; allow at most two diagnosed retries per new configuration within the total budget. Preserve failed, adverse and inconclusive results and record amendments.
- Keep biological and technical replication distinct. Separate source/API correctness, numerical verification, assay validity, association, causal identification and independent mechanistic confirmation.

## Deliverable

A trajectory/event analysis with identity and sampling uncertainty. Save actual commands, versions, resources, raw evidence, artifact identities, uncertainty, unresolved alternatives and one next discriminating action.

## Resources

- [Exact task source excerpts](references/source-excerpts.json)
- [Task source reading guide](references/source-notes.md)
- [Biological study record](templates/study-record.json)
- [Mechanism and measurement record](templates/biological-model.json)
