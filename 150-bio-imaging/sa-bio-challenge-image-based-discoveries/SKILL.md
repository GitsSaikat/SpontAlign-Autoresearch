---
name: sa-bio-challenge-image-based-discoveries
description: "Use when you need to test whether an imaging result reflects biology or acquisition artifacts."
---

# Challenge image-based discoveries

## Inputs and scope

Recover the biological question, organism/context, existing evidence, code/data, prior decisions and resource budget. Infer routine defaults and record assumptions; ask only for indispensable intent, access or authorization. Read [the biology scientific contract](references/bio-scientific-contract.md), [shared execution contract](references/research-contract.md) and [method decision card](references/method-decision-card.md). Define the explanation or scientific decision this study could change.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Recover the selected image-derived claim, all processing searches and independent specimens.
2. Construct artifact rivals involving illumination, staining, plate position, leakage and segmentation.
3. Apply matched negative controls, annotation audits and justified preprocessing perturbations.
4. Freeze the claim and test fresh specimens or an orthogonal measurement at a practical effect threshold.
5. Retain failures and revise the biological explanation or measurement pipeline according to the evidence.

## Checks and failure handling

- Random patches from the same specimen can leak into evaluation and make an artifact look like a general biological discovery.
- Verify a tiny supported case before scaling. Declare time, memory, candidate and precision caps; allow at most two diagnosed retries per new configuration within the total budget. Preserve failed, adverse and inconclusive results and record amendments.
- Keep biological and technical replication distinct. Separate source/API correctness, numerical verification, assay validity, association, causal identification and independent mechanistic confirmation.

## Deliverable

An adversarial imaging audit and independently evaluable confirmation plan. Save actual commands, versions, resources, raw evidence, artifact identities, uncertainty, unresolved alternatives and one next discriminating action.

## Resources

- [Exact task source excerpts](references/source-excerpts.json)
- [Task source reading guide](references/source-notes.md)
- [Biological study record](templates/study-record.json)
- [Mechanism and measurement record](templates/biological-model.json)
