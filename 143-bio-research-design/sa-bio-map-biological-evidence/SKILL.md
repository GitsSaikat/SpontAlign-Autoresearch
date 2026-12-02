---
name: sa-bio-map-biological-evidence
description: "Use when you need to synthesize biological studies into a tractable research gap."
---

# Map biological evidence

## Inputs and scope

Recover the biological question, organism/context, existing evidence, code/data, prior decisions and resource budget. Infer routine defaults and record assumptions; ask only for indispensable intent, access or authorization. Read [the biology scientific contract](references/bio-scientific-contract.md), [shared execution contract](references/research-contract.md) and [method decision card](references/method-decision-card.md). Define the explanation or scientific decision this study could change.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Define organism, tissue, population, biological condition, measurement and intended scope of transfer.
2. Extract primary-study methods, biological units, designs, effect sizes, uncertainty and negative findings.
3. Separate perturbational evidence, observational association, computational prediction and inferred molecular activity.
4. Explain disagreement using sampling, species/context, assay, processing, confounding and experimental power.
5. Choose a gap whose resolution changes a mechanism belief and specify the smallest informative study.

## Checks and failure handling

- Documentation is not a literature review or evidence that a biological intervention works. Record missing primary studies and unavailable data.
- Verify a tiny supported case before scaling. Declare time, memory, candidate and precision caps; allow at most two diagnosed retries per new configuration within the total budget. Preserve failed, adverse and inconclusive results and record amendments.
- Keep biological and technical replication distinct. Separate source/API correctness, numerical verification, assay validity, association, causal identification and independent mechanistic confirmation.

## Deliverable

An attributable evidence matrix and prioritized biological question. Save actual commands, versions, resources, raw evidence, artifact identities, uncertainty, unresolved alternatives and one next discriminating action.

## Resources

- [Exact task source excerpts](references/source-excerpts.json)
- [Task source reading guide](references/source-notes.md)
- [Biological study record](templates/study-record.json)
- [Mechanism and measurement record](templates/biological-model.json)
