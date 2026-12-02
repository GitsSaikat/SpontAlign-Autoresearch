---
name: sa-bio-resolve-biological-replication
description: "Use when you need to identify experimental units and avoid biological pseudoreplication."
---

# Resolve biological replication

## Inputs and scope

Recover the biological question, organism/context, existing evidence, code/data, prior decisions and resource budget. Infer routine defaults and record assumptions; ask only for indispensable intent, access or authorization. Read [the biology scientific contract](references/bio-scientific-contract.md), [shared execution contract](references/research-contract.md) and [method decision card](references/method-decision-card.md). Define the explanation or scientific decision this study could change.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Map donor, organism, litter, culture, preparation, batch, well, specimen, cell, field and repeated time to their parent units.
2. Identify where treatment was assigned and which units were independently sampled or randomized.
3. Choose aggregation, hierarchical modeling or resampling that matches the estimand and allocation structure.
4. Inspect within-unit correlation and distinguish more precise measurement from increased biological replication.
5. Report independent-unit counts, technical repeats, uncertainty and the population that the design supports.

## Checks and failure handling

- A random-effect term cannot manufacture replication when treatment and donor or batch are perfectly confounded.
- Verify a tiny supported case before scaling. Declare time, memory, candidate and precision caps; allow at most two diagnosed retries per new configuration within the total budget. Preserve failed, adverse and inconclusive results and record amendments.
- Keep biological and technical replication distinct. Separate source/API correctness, numerical verification, assay validity, association, causal identification and independent mechanistic confirmation.

## Deliverable

An experimental-unit map and dependence-aware analysis contract. Save actual commands, versions, resources, raw evidence, artifact identities, uncertainty, unresolved alternatives and one next discriminating action.

## Resources

- [Exact task source excerpts](references/source-excerpts.json)
- [Task source reading guide](references/source-notes.md)
- [Biological study record](templates/study-record.json)
- [Mechanism and measurement record](templates/biological-model.json)
- [Biological-unit table checker](scripts/check_biological_units.py): run with the [example unit table](templates/biological-units.csv) or an explicit study mapping. This checks supplied labels and counts; it cannot establish independence or design validity.
