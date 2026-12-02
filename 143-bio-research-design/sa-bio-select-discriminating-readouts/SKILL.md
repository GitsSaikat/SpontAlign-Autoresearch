---
name: sa-bio-select-discriminating-readouts
description: "Use when you need to choose measurements that separate biological mechanisms."
---

# Select discriminating biological readouts

## Inputs and scope

Recover the biological question, organism/context, existing evidence, code/data, prior decisions and resource budget. Infer routine defaults and record assumptions; ask only for indispensable intent, access or authorization. Read [the biology scientific contract](references/bio-scientific-contract.md), [shared execution contract](references/research-contract.md) and [method decision card](references/method-decision-card.md). Define the explanation or scientific decision this study could change.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. List predictions and nuisance sensitivity for each candidate molecular, cellular or organismal readout.
2. Compare specificity to the mechanism with sensitivity to cell composition, growth, viability, batch and instrument response.
3. Use identifiable combinations, temporal contrasts or orthogonal assays when they separate otherwise equivalent predictions.
4. Include detection limits, dynamic range, measurement error and practical effect size in the design.
5. Freeze a small primary readout set and state how favorable, adverse and null outcomes change the explanation.

## Checks and failure handling

- A downstream signature can reflect several upstream causes. Selective choice of a favorable readout makes confirmation exploratory.
- Verify a tiny supported case before scaling. Declare time, memory, candidate and precision caps; allow at most two diagnosed retries per new configuration within the total budget. Preserve failed, adverse and inconclusive results and record amendments.
- Keep biological and technical replication distinct. Separate source/API correctness, numerical verification, assay validity, association, causal identification and independent mechanistic confirmation.

## Deliverable

A mechanism/readout matrix and a decision-linked measurement plan. Save actual commands, versions, resources, raw evidence, artifact identities, uncertainty, unresolved alternatives and one next discriminating action.

## Resources

- [Exact task source excerpts](references/source-excerpts.json)
- [Task source reading guide](references/source-notes.md)
- [Biological study record](templates/study-record.json)
- [Mechanism and measurement record](templates/biological-model.json)
