---
name: sa-bio-integrate-proteomic-evidence
description: "Use when you need to compare protein and other omics evidence without conflating biological layers."
---

# Integrate proteomic evidence

## Inputs and scope

Recover the biological question, organism/context, existing evidence, code/data, prior decisions and resource budget. Infer routine defaults and record assumptions; ask only for indispensable intent, access or authorization. Read [the biology scientific contract](references/bio-scientific-contract.md), [shared execution contract](references/research-contract.md) and [method decision card](references/method-decision-card.md). Define the explanation or scientific decision this study could change.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Define matched samples, molecular layers, time points and the proposed mechanism.
2. Validate identifier/protein-group mapping and preserve measurement-specific uncertainty.
3. Compare prespecified directional or temporal predictions rather than only overlapping significant lists.
4. Investigate disagreement through turnover, translation, composition, assay coverage and sampling.
5. Choose one orthogonal measurement that distinguishes the leading biological explanations.

## Checks and failure handling

- RNA/protein agreement or disagreement alone does not establish translational regulation or a causal pathway.
- Verify a tiny supported case before scaling. Declare time, memory, candidate and precision caps; allow at most two diagnosed retries per new configuration within the total budget. Preserve failed, adverse and inconclusive results and record amendments.
- Keep biological and technical replication distinct. Separate source/API correctness, numerical verification, assay validity, association, causal identification and independent mechanistic confirmation.

## Deliverable

A cross-layer evidence matrix and discriminating follow-up. Save actual commands, versions, resources, raw evidence, artifact identities, uncertainty, unresolved alternatives and one next discriminating action.

## Resources

- [Exact task source excerpts](references/source-excerpts.json)
- [Task source reading guide](references/source-notes.md)
- [Biological study record](templates/study-record.json)
- [Mechanism and measurement record](templates/biological-model.json)
