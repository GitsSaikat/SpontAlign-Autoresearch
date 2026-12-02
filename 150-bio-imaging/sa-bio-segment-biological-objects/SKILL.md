---
name: sa-bio-segment-biological-objects
description: "Use when you need to measure cells or structures using validated segmentation."
---

# Segment biological objects

## Inputs and scope

Recover the biological question, organism/context, existing evidence, code/data, prior decisions and resource budget. Infer routine defaults and record assumptions; ask only for indispensable intent, access or authorization. Read [the biology scientific contract](references/bio-scientific-contract.md), [shared execution contract](references/research-contract.md) and [method decision card](references/method-decision-card.md). Define the explanation or scientific decision this study could change.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Define object boundaries, annotation rules, biological contexts and intended measurements.
2. Split specimens/donors before model selection or fine-tuning and retain representative independent annotations.
3. Choose documented models/settings and evaluate object-level errors, boundary quality and downstream measurement bias.
4. Audit merges, splits, missed objects and performance across conditions, morphologies and acquisition batches.
5. Freeze the selected pipeline and preserve uncertain labels and human corrections with provenance.

## Checks and failure handling

- High pixel overlap can coexist with biased cell counts or size estimates. Condition-dependent segmentation errors can create a false phenotype.
- Verify a tiny supported case before scaling. Declare time, memory, candidate and precision caps; allow at most two diagnosed retries per new configuration within the total budget. Preserve failed, adverse and inconclusive results and record amendments.
- Keep biological and technical replication distinct. Separate source/API correctness, numerical verification, assay validity, association, causal identification and independent mechanistic confirmation.

## Deliverable

A specimen-held-out segmentation report and measurement-error audit. Save actual commands, versions, resources, raw evidence, artifact identities, uncertainty, unresolved alternatives and one next discriminating action.

## Resources

- [Exact task source excerpts](references/source-excerpts.json)
- [Task source reading guide](references/source-notes.md)
- [Biological study record](templates/study-record.json)
- [Mechanism and measurement record](templates/biological-model.json)
