---
name: sa-bio-design-population-genetic-simulations
description: "Use when you need to simulate evolutionary hypotheses with explicit demographic and mutation conventions."
---

# Design population-genetic simulations

## Inputs and scope

Recover the biological question, organism/context, existing evidence, code/data, prior decisions and resource budget. Infer routine defaults and record assumptions; ask only for indispensable intent, access or authorization. Read [the biology scientific contract](references/bio-scientific-contract.md), [shared execution contract](references/research-contract.md) and [method decision card](references/method-decision-card.md). Define the explanation or scientific decision this study could change.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Define populations, sampling, demographic history, recombination, mutation and target statistics.
2. Record haploid/diploid conventions, generation/time units, sequence length and rate units.
3. Check model ordering, event consistency and simple known limits before scaling.
4. Simulate a bounded candidate family with separate ancestry/mutation seeds and retained metadata.
5. Compare prespecified predictions against ascertainment-matched evidence and retain model alternatives.

## Checks and failure handling

- A demographic simulation fitting selected summaries does not uniquely identify historical population events.
- Verify a tiny supported case before scaling. Declare time, memory, candidate and precision caps; allow at most two diagnosed retries per new configuration within the total budget. Preserve failed, adverse and inconclusive results and record amendments.
- Keep biological and technical replication distinct. Separate source/API correctness, numerical verification, assay validity, association, causal identification and independent mechanistic confirmation.

## Deliverable

A versioned simulation protocol and matched prediction comparison. Save actual commands, versions, resources, raw evidence, artifact identities, uncertainty, unresolved alternatives and one next discriminating action.

## Resources

- [Exact task source excerpts](references/source-excerpts.json)
- [Task source reading guide](references/source-notes.md)
- [Biological study record](templates/study-record.json)
- [Mechanism and measurement record](templates/biological-model.json)
