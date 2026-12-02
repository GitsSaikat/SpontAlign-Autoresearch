---
name: sa-bio-compare-sequences-and-annotations
description: "Use when you need to test biological sequence similarities without overstating function."
---

# Compare sequences and annotations

## Inputs and scope

Recover the biological question, organism/context, existing evidence, code/data, prior decisions and resource budget. Infer routine defaults and record assumptions; ask only for indispensable intent, access or authorization. Read [the biology scientific contract](references/bio-scientific-contract.md), [shared execution contract](references/research-contract.md) and [method decision card](references/method-decision-card.md). Define the explanation or scientific decision this study could change.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Define the evolutionary or functional question, comparison units and annotation provenance.
2. Choose alignment, motif or sequence-comparison assumptions matched to alphabet, length and expected homology.
3. Inspect scoring, gaps, low complexity, ambiguity, orientation and multiple-comparison effects.
4. Check known positive/negative cases and robustness to alignment and annotation choices.
5. Report similarity evidence with uncertainty and propose an orthogonal functional or evolutionary test.

## Checks and failure handling

- Sequence similarity and annotation transfer are hypotheses about function, not experimental confirmation. Shared ancestry changes the independence of comparisons.
- Verify a tiny supported case before scaling. Declare time, memory, candidate and precision caps; allow at most two diagnosed retries per new configuration within the total budget. Preserve failed, adverse and inconclusive results and record amendments.
- Keep biological and technical replication distinct. Separate source/API correctness, numerical verification, assay validity, association, causal identification and independent mechanistic confirmation.

## Deliverable

An interpretable sequence comparison and bounded annotation claim. Save actual commands, versions, resources, raw evidence, artifact identities, uncertainty, unresolved alternatives and one next discriminating action.

## Resources

- [Exact task source excerpts](references/source-excerpts.json)
- [Task source reading guide](references/source-notes.md)
- [Biological study record](templates/study-record.json)
- [Mechanism and measurement record](templates/biological-model.json)
