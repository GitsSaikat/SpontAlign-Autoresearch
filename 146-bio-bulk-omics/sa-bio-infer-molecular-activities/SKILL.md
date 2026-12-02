---
name: sa-bio-infer-molecular-activities
description: "Use when you need to estimate functional activity proxies from omics measurements."
---

# Infer molecular activities

## Inputs and scope

Recover the biological question, organism/context, existing evidence, code/data, prior decisions and resource budget. Infer routine defaults and record assumptions; ask only for indispensable intent, access or authorization. Read [the biology scientific contract](references/bio-scientific-contract.md), [shared execution contract](references/research-contract.md) and [method decision card](references/method-decision-card.md). Define the explanation or scientific decision this study could change.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Define the latent activity, measured assay and prior network or gene-set resource.
2. Inspect organism/context coverage, edge signs/weights, identifier mapping and overlap with the measured universe.
3. Apply only supported scoring methods with explicit normalization and control comparisons.
4. Challenge scores under alternative resources, missing genes, composition and assay noise.
5. Validate against an independent readout or perturbation before treating a proxy as mechanistic evidence.

## Checks and failure handling

- An inferred transcription-factor or pathway score is not a direct measurement of activity or proof of a causal regulator.
- Verify a tiny supported case before scaling. Declare time, memory, candidate and precision caps; allow at most two diagnosed retries per new configuration within the total budget. Preserve failed, adverse and inconclusive results and record amendments.
- Keep biological and technical replication distinct. Separate source/API correctness, numerical verification, assay validity, association, causal identification and independent mechanistic confirmation.

## Deliverable

An activity-proxy report with resource sensitivity and validation priorities. Save actual commands, versions, resources, raw evidence, artifact identities, uncertainty, unresolved alternatives and one next discriminating action.

## Resources

- [Exact task source excerpts](references/source-excerpts.json)
- [Task source reading guide](references/source-notes.md)
- [Biological study record](templates/study-record.json)
- [Mechanism and measurement record](templates/biological-model.json)
