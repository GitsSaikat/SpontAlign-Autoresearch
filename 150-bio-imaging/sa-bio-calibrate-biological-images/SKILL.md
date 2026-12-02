---
name: sa-bio-calibrate-biological-images
description: "Use when you need to preserve quantitative biological meaning through image processing."
---

# Calibrate biological images

## Inputs and scope

Recover the biological question, organism/context, existing evidence, code/data, prior decisions and resource budget. Infer routine defaults and record assumptions; ask only for indispensable intent, access or authorization. Read [the biology scientific contract](references/bio-scientific-contract.md), [shared execution contract](references/research-contract.md) and [method decision card](references/method-decision-card.md). Define the explanation or scientific decision this study could change.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Define specimen, acquisition settings, channels, physical dimensions and the biological measurand.
2. Inspect bit depth, intensity scaling, saturation, illumination, background and channel cross-talk.
3. Validate calibration and preprocessing on supplied controls while retaining untouched images.
4. Check that registration, denoising and contrast changes preserve the quantity being measured.
5. Report measurement uncertainty and distinguish display adjustments from quantitative transformations.

## Checks and failure handling

- A brighter displayed image is not necessarily higher biological abundance. Nonlinear enhancement can invalidate intensity comparisons.
- Verify a tiny supported case before scaling. Declare time, memory, candidate and precision caps; allow at most two diagnosed retries per new configuration within the total budget. Preserve failed, adverse and inconclusive results and record amendments.
- Keep biological and technical replication distinct. Separate source/API correctness, numerical verification, assay validity, association, causal identification and independent mechanistic confirmation.

## Deliverable

An acquisition/calibration contract and traceable preprocessing record. Save actual commands, versions, resources, raw evidence, artifact identities, uncertainty, unresolved alternatives and one next discriminating action.

## Resources

- [Exact task source excerpts](references/source-excerpts.json)
- [Task source reading guide](references/source-notes.md)
- [Biological study record](templates/study-record.json)
- [Mechanism and measurement record](templates/biological-model.json)
