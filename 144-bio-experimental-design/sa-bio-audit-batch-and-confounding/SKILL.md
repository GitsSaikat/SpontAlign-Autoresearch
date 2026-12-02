---
name: sa-bio-audit-batch-and-confounding
description: "Use when you need to separate biological variation from batch and selection artifacts."
---

# Audit batch effects and confounding

## Inputs and scope

Recover the biological question, organism/context, existing evidence, code/data, prior decisions and resource budget. Infer routine defaults and record assumptions; ask only for indispensable intent, access or authorization. Read [the biology scientific contract](references/bio-scientific-contract.md), [shared execution contract](references/research-contract.md) and [method decision card](references/method-decision-card.md). Define the explanation or scientific decision this study could change.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Map biological condition against donor, site, processing date, plate, assay chemistry and sample inclusion.
2. Check design-matrix rank and common support before fitting or integrating datasets.
3. Use controls and within-batch comparisons to diagnose nuisance variation while retaining biological signal.
4. Compare justified adjustment strategies and inspect effects on the primary biological contrast and subgroups.
5. If biological condition is inseparable from batch, report nonidentification and design a cross-batch replication.

## Checks and failure handling

- A visually mixed embedding does not prove batch removal or biological validity; integration cannot recover an unobserved counterfactual.
- Verify a tiny supported case before scaling. Declare time, memory, candidate and precision caps; allow at most two diagnosed retries per new configuration within the total budget. Preserve failed, adverse and inconclusive results and record amendments.
- Keep biological and technical replication distinct. Separate source/API correctness, numerical verification, assay validity, association, causal identification and independent mechanistic confirmation.

## Deliverable

A confounding audit, supported adjustment plan and narrower conclusion where needed. Save actual commands, versions, resources, raw evidence, artifact identities, uncertainty, unresolved alternatives and one next discriminating action.

## Resources

- [Exact task source excerpts](references/source-excerpts.json)
- [Task source reading guide](references/source-notes.md)
- [Biological study record](templates/study-record.json)
- [Mechanism and measurement record](templates/biological-model.json)
