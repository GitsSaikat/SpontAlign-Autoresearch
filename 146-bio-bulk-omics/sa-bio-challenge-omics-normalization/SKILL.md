---
name: sa-bio-challenge-omics-normalization
description: "Use when you need to assess whether normalization changes the biological question."
---

# Challenge omics normalization

## Inputs and scope

Recover the biological question, organism/context, existing evidence, code/data, prior decisions and resource budget. Infer routine defaults and record assumptions; ask only for indispensable intent, access or authorization. Read [the biology scientific contract](references/bio-scientific-contract.md), [shared execution contract](references/research-contract.md) and [method decision card](references/method-decision-card.md). Define the explanation or scientific decision this study could change.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Define relative versus absolute abundance and the assay sampling mechanism.
2. Inspect library depth, composition, global shifts, controls and the assumptions of candidate normalizations.
3. Compare justified transformations on fixed samples and prespecified biological contrasts.
4. Use controls or external measurements to assess global-change interpretations and uncertainty.
5. Retain raw values and report conclusions that change under credible normalization assumptions.

## Checks and failure handling

- A global biological shift can violate relative-normalization assumptions. Housekeeping genes and spike-ins need their own stability evidence.
- Verify a tiny supported case before scaling. Declare time, memory, candidate and precision caps; allow at most two diagnosed retries per new configuration within the total budget. Preserve failed, adverse and inconclusive results and record amendments.
- Keep biological and technical replication distinct. Separate source/API correctness, numerical verification, assay validity, association, causal identification and independent mechanistic confirmation.

## Deliverable

A normalization sensitivity audit and a supported abundance interpretation. Save actual commands, versions, resources, raw evidence, artifact identities, uncertainty, unresolved alternatives and one next discriminating action.

## Resources

- [Exact task source excerpts](references/source-excerpts.json)
- [Task source reading guide](references/source-notes.md)
- [Biological study record](templates/study-record.json)
- [Mechanism and measurement record](templates/biological-model.json)
